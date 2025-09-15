from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.conf import settings
import json
import requests
import PyPDF2
from io import BytesIO
import magic
import os

def index(request):
    """
    Página principal com formulários para classificação de emails
    """
    return render(request, 'app/index.html')

def validate_file_type(file):
    """
    Valida rigorosamente o tipo de arquivo usando múltiplas verificações
    """
    # Configurações de validação
    MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS = ['.pdf', '.txt']
    ALLOWED_MIME_TYPES = ['application/pdf', 'text/plain']
    
    # Verificar tamanho do arquivo
    if file.size > MAX_FILE_SIZE:
        raise ValueError(f"Arquivo muito grande. Tamanho máximo: {MAX_FILE_SIZE // 1024 // 1024}MB")
    
    # Verificar extensão do arquivo
    file_extension = os.path.splitext(file.name.lower())[1]
    if file_extension not in ALLOWED_EXTENSIONS:
        raise ValueError(f"Extensão não permitida: {file_extension}. Use apenas: {', '.join(ALLOWED_EXTENSIONS)}")
    
    # Ler os primeiros bytes para verificação
    file.seek(0)
    file_content = file.read(1024)  # Ler primeiros 1KB
    file.seek(0)  # Resetar posição
    
    # Verificar magic bytes (assinatura binária)
    try:
        mime_type = magic.from_buffer(file_content, mime=True)
    except:
        # Fallback para verificação manual se python-magic não estiver disponível
        mime_type = validate_file_signature(file_content, file_extension)
    
    # Verificar tipo MIME
    if mime_type not in ALLOWED_MIME_TYPES:
        raise ValueError(f"Tipo de arquivo não permitido: {mime_type}. Arquivo pode estar corrompido ou ser de tipo inválido.")
    
    # Verificações específicas por tipo
    if file_extension == '.pdf':
        validate_pdf_file(file)
    elif file_extension == '.txt':
        validate_txt_file(file)
    
    return True

def validate_file_signature(file_content, extension):
    """
    Validação manual de assinatura de arquivo (fallback)
    """
    if extension == '.pdf':
        # PDF deve começar com %PDF-
        if not file_content.startswith(b'%PDF-'):
            raise ValueError("Arquivo PDF inválido: assinatura não encontrada")
        return 'application/pdf'
    
    elif extension == '.txt':
        # TXT deve ser texto válido
        try:
            file_content.decode('utf-8')
            return 'text/plain'
        except UnicodeDecodeError:
            try:
                file_content.decode('latin-1')
                return 'text/plain'
            except:
                raise ValueError("Arquivo TXT inválido: não é um arquivo de texto válido")
    
    raise ValueError("Tipo de arquivo não suportado")

def validate_pdf_file(file):
    """
    Validação específica para arquivos PDF
    """
    try:
        file.seek(0)
        pdf_reader = PyPDF2.PdfReader(BytesIO(file.read()))
        
        # Verificar se o PDF tem pelo menos uma página
        if len(pdf_reader.pages) == 0:
            raise ValueError("PDF vazio ou corrompido")
        
        # Tentar extrair texto da primeira página para verificar integridade
        first_page = pdf_reader.pages[0]
        first_page.extract_text()
        
        file.seek(0)  # Resetar posição
        return True
        
    except Exception as e:
        raise ValueError(f"PDF inválido ou corrompido: {str(e)}")

def validate_txt_file(file):
    """
    Validação específica para arquivos TXT
    """
    try:
        file.seek(0)
        content = file.read()
        
        # Verificar se é texto válido
        try:
            decoded_content = content.decode('utf-8')
        except UnicodeDecodeError:
            try:
                decoded_content = content.decode('latin-1')
            except:
                raise ValueError("Arquivo não é um texto válido")
        
        # Verificar se tem conteúdo
        if not decoded_content.strip():
            raise ValueError("Arquivo de texto está vazio")
        
        # Verificar se não contém muitos caracteres binários (indicativo de arquivo não-texto)
        text_chars = sum(1 for char in decoded_content if char.isprintable() or char.isspace())
        if len(decoded_content) > 0 and text_chars / len(decoded_content) < 0.7:
            raise ValueError("Arquivo contém muitos caracteres binários, pode não ser um arquivo de texto válido")
        
        file.seek(0)  # Resetar posição
        return True
        
    except Exception as e:
        raise ValueError(f"Arquivo TXT inválido: {str(e)}")

def extract_text_from_pdf(pdf_file):
    try:
        pdf_reader = PyPDF2.PdfReader(BytesIO(pdf_file.read()))
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Erro ao processar PDF: {str(e)}")

def extract_text_from_txt(txt_file):
    try:
        return txt_file.read().decode('utf-8').strip()
    except UnicodeDecodeError:
        try:
            txt_file.seek(0)
            return txt_file.read().decode('latin-1').strip()
        except Exception as e:
            raise Exception(f"Erro ao processar arquivo TXT: {str(e)}")

def create_email_analysis_prompt(email_content):
    return f"""
        Analise o seguinte email e forneça uma resposta estruturada em JSON com as seguintes informações:

        1. **Classificação**: Classifique o email em uma das categorias:
        - "Produtivo": Emails que requerem uma ação ou resposta específica (ex.: solicitações de suporte técnico, atualização sobre casos em aberto, dúvidas sobre o sistema, solicitações de trabalho)
        - "Improdutivo": Emails que não necessitam de uma ação imediata (ex.: mensagens de felicitações, agradecimentos, convites sociais)

        2. **Justificativa**: Explique brevemente por que o email foi classificado dessa forma

        3. **Sugestão de Resposta**: Forneça uma sugestão de resposta automática apropriada para a classificação

        Email para análise:
        ---
        {email_content}
        ---

        Responda APENAS em formato JSON válido seguindo esta estrutura:
        {{
            "classificacao": "Produtivo" ou "Improdutivo",
            "justificativa": "Explicação da classificação",
            "sugestao_resposta": "Texto da resposta sugerida"
        }}
"""

@csrf_exempt
@require_http_methods(["POST"])
def gemini_chat(request):
    try:
        api_key = getattr(settings, 'GEMINI_API_KEY', None)
        if not api_key:
            return JsonResponse({'error': 'GEMINI_API_KEY not configured'}, status=500)
        
        email_content = ""
        input_type = ""
        
        text_input = request.POST.get('text', '').strip()
        
        files = request.FILES.getlist('file')
        
        inputs_provided = []
        if text_input:
            inputs_provided.append("text")
        if files:
            inputs_provided.append("file")
        
        if len(inputs_provided) == 0:
            return JsonResponse({
                'error': 'Nenhum conteúdo fornecido. Envie texto ou arquivo (PDF/TXT).'
            }, status=400)
        
        if len(inputs_provided) > 1:
            return JsonResponse({
                'error': 'Envie apenas um tipo de input: texto OU arquivo, não ambos.'
            }, status=400)
        
        if len(files) > 1:
            return JsonResponse({
                'error': 'Envie apenas um arquivo por vez.'
            }, status=400)
        
        if text_input:
            email_content = text_input
            input_type = "text"
        
        elif files:
            file = files[0]
            
            # Validação rigorosa do arquivo
            try:
                validate_file_type(file)
            except ValueError as e:
                return JsonResponse({
                    'error': f'Arquivo inválido: {str(e)}'
                }, status=400)
            
            filename = file.name.lower()
            
            if filename.endswith('.pdf'):
                try:
                    email_content = extract_text_from_pdf(file)
                    input_type = "pdf"
                except Exception as e:
                    return JsonResponse({
                        'error': f'Erro ao processar PDF: {str(e)}'
                    }, status=400)
            elif filename.endswith('.txt'):
                try:
                    email_content = extract_text_from_txt(file)
                    input_type = "txt"
                except Exception as e:
                    return JsonResponse({
                        'error': f'Erro ao processar arquivo TXT: {str(e)}'
                    }, status=400)
            else:
                return JsonResponse({
                    'error': 'Formato de arquivo não suportado. Use apenas PDF ou TXT.'
                }, status=400)
        
        if not email_content:
            return JsonResponse({
                'error': 'Nenhum conteúdo foi encontrado no input fornecido.'
            }, status=400)
        
        analysis_prompt = create_email_analysis_prompt(email_content)
        
        url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"
        
        headers = {
            'Content-Type': 'application/json',
            'X-goog-api-key': api_key
        }
        
        payload = {
            "contents": [
                {
                    "parts": [
                        {
                            "text": analysis_prompt
                        }
                    ]
                }
            ]
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            gemini_response = response.json()
            
            try:
                ai_text = gemini_response['candidates'][0]['content']['parts'][0]['text']
                
                try:
                    clean_text = ai_text.strip()
                    if clean_text.startswith('```json'):
                        clean_text = clean_text[7:]
                    if clean_text.endswith('```'):
                        clean_text = clean_text[:-3]
                    clean_text = clean_text.strip()
                    
                    analysis_result = json.loads(clean_text)
                    
                    return JsonResponse({
                        'success': True,
                        'input_type': input_type,
                        'email_content': email_content[:200] + "..." if len(email_content) > 200 else email_content,
                        'analysis': analysis_result,
                        'raw_ai_response': ai_text
                    })
                    
                except json.JSONDecodeError:
                    return JsonResponse({
                        'success': True,
                        'input_type': input_type,
                        'email_content': email_content[:200] + "..." if len(email_content) > 200 else email_content,
                        'analysis': {
                            'classificacao': 'Erro no parsing',
                            'justificativa': 'Não foi possível processar a resposta da IA',
                            'sugestao_resposta': ai_text
                        },
                        'raw_ai_response': ai_text
                    })
                    
            except (KeyError, IndexError) as e:
                return JsonResponse({
                    'error': f'Erro ao processar resposta da IA: {str(e)}',
                    'raw_response': gemini_response
                }, status=500)
        else:
            return JsonResponse({
                'error': f'Gemini API error: {response.status_code}',
                'details': response.text
            }, status=response.status_code)
            
    except Exception as e:
        return JsonResponse({'error': f'Internal error: {str(e)}'}, status=500)