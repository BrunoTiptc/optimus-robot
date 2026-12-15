## Instruções Gerais

Este documento reúne todas as instruções necessárias para o uso, desenvolvimento e manutenção do projeto Optimus Robot, de forma clara e sem emojis.

### Como rodar o Optimus Robot
1. Abra o Docker Desktop e aguarde até que esteja rodando.
2. Abra a pasta `optimus-robot` no VS Code.
3. No terminal do VS Code, execute:
	```bash
	docker compose up -d --build
	```
4. Para verificar a API, abra `http://localhost:8000/health`; para acessar o Swagger, abra `http://localhost:8000/docs`.

O arquivo `.env` e a chave Firebase são opcionais para iniciar Redis e Brain-Core. Sem a chave, o Firestore fica offline. Para habilitá-lo, salve a chave privada da conta de serviço em `brain-core/optimus-key.json`; o arquivo é ignorado pelo Git e não deve ser compartilhado ou commitado.

Para iniciar o sistema completo pela opção 1 do launcher, clone também o repositório Vision-Core ao lado de `optimus-robot` e execute `.\setup.ps1` dentro da pasta `vision-core`. O launcher e o setup usam os caminhos curtos do Windows, necessários porque o dlib não abre modelos em caminhos como `Área de Trabalho`. O setup cria `vision-core\venv`, exigido pelo launcher. Se o volume não tiver caminhos curtos habilitados, mova os clones para um caminho ASCII, como `C:\dev\Optimus`. A opção 2 inicia apenas Brain-Core e Redis.

### Como usar o sistema
1. Siga o guia de instalação no README.
2. Execute o ambiente conforme descrito no docker-compose.
3. Utilize a API conforme a documentação técnica.

### Como contribuir
- Faça um fork do repositório.
- Crie uma branch para sua feature ou correção.
- Envie um pull request detalhando as mudanças.

### Dicas e Boas Práticas
- Mantenha o código limpo e documentado.
- Sempre atualize este documento ao adicionar novas funcionalidades.

### Testar o Fluxo
1. Inicie todos os containers com `docker-compose up`.
2. Acesse a API na porta configurada.
3. Realize requisições de teste conforme exemplos na documentação.

### Atualizar Dependências
1. Acesse a pasta do serviço desejado.
2. Execute o comando de atualização de dependências (ex: `pip install -r requirements.txt`).

### Compatibilidade e CI
- O Brain-Core suporta Python 3.11 e 3.12; Python 3.12 é recomendado. A versão 3.13+ não é compatível com o NumPy 1.26.3 fixado.
- Instale dependências usando `python -m pip install -r requirements-dev.txt` dentro de um ambiente virtual suportado.
- Os workflows do GitHub Actions testam Python 3.11 e 3.12, iniciam os serviços Docker sem credenciais locais e validam as dependências/modelos do Vision-Core.
- Credenciais de CI devem ser armazenadas nos secrets do provedor, nunca em `.env`, arquivos JSON commitados ou logs.

### Backup de Dados
1. Identifique os arquivos de dados importantes.
2. Realize cópias de segurança periodicamente.

### Contato
Em caso de dúvidas, entre em contato com o responsável pelo projeto.
