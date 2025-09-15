# 🌟 Yoda E-mail Classifier

> *"Do or do not, there is no try. Classify emails, you must."*

Um sistema inteligente de classificação de emails desenvolvido com **sabedoria Jedi** e tecnologia de ponta. Este projeto utiliza Inteligência Artificial para categorizar emails em **Produtivo** ou **Improdutivo** e sugerir respostas automáticas.

## 🎯 Sobre o Projeto

O **Yoda E-mail Classifier** foi desenvolvido como parte de uma prova técnica, adotando a temática do **Mestre Yoda** de Star Wars para criar uma experiência única e memorável. O sistema combina funcionalidade empresarial robusta com uma interface visual épica inspirada no universo Jedi.

## 🚀 Deploy

O projeto está deployado no **Render** e pode ser acessado através do link de produção.

**🔗 Link do Deploy:** [Em breve]

## 🛠️ Tecnologias Utilizadas

### **Backend**
- **Django 4.2.24** - Framework web Python
- **Python 3.11** - Linguagem de programação
- **Google Gemini 2.0 Flash** - IA para análise e classificação de emails
- **Gunicorn 21.2.0** - Servidor WSGI para produção
- **WhiteNoise 6.6.0** - Servir arquivos estáticos em produção

### **Processamento de Arquivos**
- **PyPDF2 3.0.1** - Extração de texto de arquivos PDF (OCR)
- **python-magic 0.4.27** - Detecção de tipos de arquivo por magic bytes
- **Validação rigorosa** - Múltiplas camadas de segurança para arquivos

### **Frontend**
- **Bootstrap 5.1.3** - Framework CSS responsivo
- **Font Awesome 6.0.0** - Ícones
- **Google Fonts (Orbitron)** - Tipografia futurística
- **JavaScript Vanilla** - Interatividade e validações
- **CSS3 com gradientes** - Visual temático Star Wars

### **Infraestrutura**
- **Docker** - Containerização
- **Render.com** - Plataforma de deploy
- **Git** - Controle de versão

### **IA e Processamento**
- **Google Gemini API** - Modelo de linguagem para análise
- **Versão:** `gemini-2.0-flash`
- **Capacidades:** Classificação de texto e geração de respostas

## 🏗️ Estrutura do Projeto

```
yoda/
├── 📁 app/                          # Aplicação Django principal
│   ├── 📁 migrations/               # Migrações do banco de dados
│   ├── 📁 static/app/              # Arquivos estáticos
│   │   └── 📁 images/              # Imagens e ícones
│   │       ├── 🖼️ favicon.svg      # Favicon animado temático
│   │       ├── 🖼️ icon.png         # Ícone principal do projeto
│   │       └── 🖼️ bg.png           # Background (se aplicável)
│   ├── 📁 templates/app/           # Templates HTML
│   │   └── 📄 index.html           # Interface principal
│   ├── 📄 admin.py                 # Configurações do admin
│   ├── 📄 apps.py                  # Configuração da app
│   ├── 📄 models.py                # Modelos de dados
│   ├── 📄 tests.py                 # Testes unitários
│   ├── 📄 urls.py                  # URLs da aplicação
│   ├── 📄 views.py                 # Lógica de negócio e APIs
│   └── 📄 __init__.py
├── 📁 yoda/                        # Configurações do projeto
│   ├── 📄 asgi.py                  # Configuração ASGI
│   ├── 📄 settings.py              # Configurações Django
│   ├── 📄 urls.py                  # URLs principais
│   ├── 📄 wsgi.py                  # Configuração WSGI
│   └── 📄 __init__.py
├── 📄 Dockerfile                   # Configuração Docker
├── 📄 .dockerignore               # Arquivos ignorados no build
├── 📄 .gitignore                  # Arquivos ignorados no Git
├── 📄 render.yaml                 # Configuração do Render
├── 📄 requirements.txt            # Dependências Python
├── 📄 manage.py                   # Utilitário Django
└── 📄 README.md                   # Este arquivo
```

## ⚙️ Funcionalidades

### 🎯 **Classificação Inteligente**
- **Produtivo:** Emails que requerem ação (suporte, dúvidas, solicitações)
- **Improdutivo:** Emails sem ação imediata (felicitações, agradecimentos)

### 📁 **Processamento de Arquivos**
- **PDF:** Extração de texto usando PyPDF2
- **TXT:** Leitura com suporte a UTF-8 e Latin-1
- **Validação rigorosa:** Magic bytes, MIME types, tamanho máximo (10MB)

### 🛡️ **Segurança**
- Validação de tipos de arquivo em múltiplas camadas
- Proteção contra arquivos maliciosos
- Sanitização de nomes de arquivos
- Verificação de integridade de PDFs

### 🎨 **Interface Temática**
- Design inspirado no universo Star Wars
- Paleta de cores Jedi (verdes e azul ciano)
- Frases do Mestre Yoda
- Animações e efeitos de "Força"
- Responsivo para todos os dispositivos

## 🔧 Como Usar

### **1. Interface Web**
1. Acesse a aplicação
2. Escolha entre duas opções:
   - **Holocron de Texto:** Cole o conteúdo do email
   - **Arquivo Jedi:** Faça upload de PDF ou TXT
3. Clique em "Usar a Força" ou "Transmitir à Força"
4. Aguarde a análise da IA
5. Veja o resultado com classificação e sugestão de resposta

### **2. API REST**
```bash
# Enviar texto
curl -X POST http://localhost:8000/email-classifier/ \
  -F 'text="Conteúdo do email aqui"'

# Enviar arquivo
curl -X POST http://localhost:8000/email-classifier/ \
  -F 'file=@caminho/para/arquivo.pdf'
```

## 🔬 Processamento de Arquivos

### **PDF (OCR)**
- **Biblioteca:** PyPDF2 3.0.1
- **Processo:**
  1. Validação de assinatura binária (`%PDF-`)
  2. Verificação de integridade
  3. Extração página por página
  4. Concatenação do texto

### **TXT**
- **Encodings suportados:** UTF-8, Latin-1
- **Validações:**
  - Verificação de caracteres binários
  - Detecção de arquivos vazios
  - Análise de proporção texto/binário

## 🤖 Inteligência Artificial

### **Google Gemini 2.0 Flash**
- **Modelo:** `gemini-2.0-flash`
- **Capacidades:**
  - Análise semântica de texto
  - Classificação contextual
  - Geração de respostas automáticas
- **Prompt Engineering:** Otimizado para classificação empresarial

## 🐳 Deploy com Docker

### **Desenvolvimento**
```bash
# Clonar repositório
git clone <repo-url>
cd yoda

# Configurar variáveis de ambiente
export GEMINI_API_KEY="sua-api-key"

# Executar com Docker
docker build -t yoda-classifier .
docker run -p 8000:8000 -e GEMINI_API_KEY=$GEMINI_API_KEY yoda-classifier
```

### **Produção (Render)**
O projeto está configurado para deploy automático no Render através do `render.yaml`:
- Build automático via Docker
- Variáveis de ambiente seguras
- Health checks configurados
- Servir arquivos estáticos com WhiteNoise

## 🌟 Características Especiais

### **Temática Yoda**
- **Visual:** Cores e gradientes do universo Star Wars
- **Linguagem:** Frases e referências do Mestre Yoda
- **Terminologia:** Holocron, Força, Conselho Jedi, Padawan
- **Ícones:** Sabres de luz, cristais, símbolos Jedi

### **Experiência do Usuário**
- Loading states com mensagens temáticas
- Animações suaves e efeitos visuais
- Feedback em tempo real
- Interface intuitiva e responsiva

## 🔐 Variáveis de Ambiente

```env
# Obrigatórias
GEMINI_API_KEY=sua-chave-do-gemini

# Opcionais
DEBUG=false
SECRET_KEY=sua-chave-secreta-django
CUSTOM_DOMAIN=seu-dominio.com
```

## 🧪 Testes

```bash
# Executar testes
python manage.py test

# Verificar cobertura
coverage run --source='.' manage.py test
coverage report
```

## 📈 Performance

- **Timeout de API:** 30 segundos
- **Tamanho máximo de arquivo:** 10MB
- **Workers Gunicorn:** 2 (configurável)
- **Compressão estática:** WhiteNoise
- **Health checks:** Configurados

## 🤝 Contribuição

Este projeto foi desenvolvido como parte de uma prova técnica, demonstrando:
- Integração com APIs de IA modernas
- Processamento seguro de arquivos
- Interface temática criativa
- Deploy em produção
- Boas práticas de desenvolvimento

## 📜 Licença

Projeto desenvolvido para fins educacionais e demonstração técnica.

---

**"Strong with the Force, this classifier is. Trust in it, you should."** ⚡✨

*Que a Força esteja com seus emails!* 🌟
