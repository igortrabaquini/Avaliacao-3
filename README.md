# Catálogo de Filmes

Projeto introdutório desenvolvido com **Django** e **SQLite**. A página inicial utiliza HTML, CSS e JavaScript puro para consumir uma API REST por `fetch`, sem recarregar a página.

## Funcionalidades

- Cadastro, listagem, consulta, atualização e exclusão de filmes (CRUD).
- Administração dos filmes pelo Django Admin.
- Interface web que consome a API.
- Validação dos campos e mensagens de erro em JSON.
- Proteção CSRF nas operações que alteram dados.

## Tecnologias

- Python
- Django 5.2
- SQLite
- HTML, CSS e JavaScript puro

## Como instalar e executar

1. Clone o repositório:

   ```bash
   git clone URL_DO_SEU_REPOSITORIO
   cd catalogo_filmes
   ```

2. Crie o ambiente virtual:

   ```bash
   python -m venv venv
   ```

3. Ative o ambiente virtual.

   Windows (Prompt de Comando):

   ```bat
   venv\\Scripts\\activate
   ```

   Windows (PowerShell):

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   Linux/macOS:

   ```bash
   source venv/bin/activate
   ```

4. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

5. Crie as tabelas do banco:

   ```bash
   python manage.py migrate
   ```

6. Carregue os três filmes de exemplo (fixture):

   ```bash
   python manage.py loaddata filmes_iniciais
   ```

7. Crie seu usuário administrador:

   ```bash
   python manage.py createsuperuser
   ```

8. Inicie o servidor:

   ```bash
   python manage.py runserver
   ```

9. Acesse:
   - Página do catálogo: http://127.0.0.1:8000/
   - Administração: http://127.0.0.1:8000/admin/

### Credenciais do administrador

Por segurança, o projeto não cria uma senha administrativa fixa. No passo `createsuperuser`, escolha seu próprio usuário e senha. Para uma demonstração local, você pode escolher `admin` como usuário e `admin123` como senha, se a validação de senha do seu ambiente permitir. Essas credenciais só existirão se você as criar.

## Rotas da API

Todas as rotas usam JSON com `JsonResponse`, exceto o DELETE bem-sucedido, que retorna `HttpResponse(status=204)` sem conteúdo.

| Método | Rota | Descrição | Corpo (JSON) | Resposta |
|---|---|---|---|---|
| GET | `/api/filmes/` | Lista todos os filmes | — | 200 + lista JSON |
| POST | `/api/filmes/` | Cria um filme | `{"titulo":"...", "genero":"...", "ano":2020, "assistido":false}` | 201 + objeto JSON / 400 erro |
| GET | `/api/filmes/<id>/` | Detalha um filme | — | 200 + objeto JSON / 404 |
| PUT | `/api/filmes/<id>/` | Atualiza um filme | `{"titulo":"...", "genero":"...", "ano":2020, "assistido":true}` | 200 + objeto JSON / 400 / 404 |
| DELETE | `/api/filmes/<id>/` | Exclui um filme | — | 204 sem conteúdo / 404 |

### Exemplo de JSON para cadastro

```json
{
  "titulo": "Interestelar",
  "genero": "Ficção científica",
  "ano": 2014,
  "assistido": false
}
```

Os campos `titulo`, `genero` e `ano` são obrigatórios. `assistido` é opcional e, se omitido, assume `false`.

## Tratamento de erros

- 400: JSON inválido ou campo obrigatório/valor inválido.
- 404: ID de filme inexistente.
- 405: método HTTP não permitido naquela rota.
- 204: exclusão realizada, sem corpo de resposta.

## Proteção CSRF

A proteção CSRF padrão do Django permanece ativada. A view da página inicial usa `ensure_csrf_cookie` para garantir o cookie `csrftoken`. O JavaScript lê esse cookie e envia seu valor no header `X-CSRFToken` em POST, PUT e DELETE. Não foi utilizado `csrf_exempt`.

## Dados de demonstração

Os três filmes iniciais estão em `filmes/fixtures/filmes_iniciais.json`. A abordagem escolhida é uma **fixture**, carregada com `python manage.py loaddata filmes_iniciais`. Assim, os dados de teste podem ser recriados facilmente após as migrations.

## Observação sobre o requirements.txt

O arquivo contém a dependência Django fixada em uma versão compatível com o projeto. Para reproduzir literalmente o comando solicitado no enunciado após instalar as dependências no seu ambiente, execute:

```bash
pip freeze > requirements.txt
```

Faça isso com o ambiente virtual ativado.
