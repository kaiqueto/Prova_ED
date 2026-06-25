1. # ERRO 1 aqui: timezone não foi importado - Template/Models.py
<!-- Correção: Uso de "from django.utils import timezone" para importar uma função que não havia sido definida. -->
2. # ERRO 2: caminho errado. Deve ser 'portal/index.html' - Templates/Views.py
<!-- Correção: Caminho de request definido erroneamente, realizada a correção com uso de "portal/index.html" -->
3. # ERRO 3: importação incorreta. Deve ser: from portal.models import Professor - Template/Forms.py
<!-- Correção: Realizada a importaçãoo correta com uso de "from portal.models import Professor" -->
4. # ERRO 4: sintaxe inválida. Deve ser: include('portal.urls') ou views.cadastro - Sistema/Urls.py
<!-- Correção: Adição de "path('cadastro/', include('portal.urls'), name='cadastro')" -->
5. # ERRO 5: 'especialidade' não existe neste modelo. O campo correto é 'disciplina' - Templates/Admin.py
<!-- Alteração do atributo de professor de "especialidade" -> "disciplina" -->
6. # ERRO 6: o app 'portal' não está registrado. Sem ele o Django não reconhece os models, migrations e templates do app. Settings/Sistema
<!-- Correção: Registro do app portal com 'django.contrib.portal' -->
7. # ERRO 7: tipo errado. IntegerField não armazena zeros à esquerda (ex: "0042" vira 42). Deve ser CharField(max_length=10) - Templates/Models.py
<!-- Correção: Alteração de interfild para Charfield para receber valores diferentes. -->
8. # ERRO 8: a view 'cadastro' não existe em views.py. Precisa ser criada ou esta linha deve ser removida - Templates/URLS.PY
<!-- Correção: View cadastro não existia, para resolver foi criada a página de cadastro "def cadastro(request): return render(request, 'portal/cadastro')" -->

# Ativar ambiente virtual
# source .venv/bin/activate           # macOS/Linux
# .venv\Scripts\activate              # Windows

# Subir o servidor de desenvolvimento
# python manage.py runserver          # acesse http://127.0.0.1:8000/

# Criar superusuário (primeiro acesso)
# python manage.py createsuperuser

# Após alterar models.py
# python manage.py makemigrations     # gera o arquivo de migration
# python manage.py migrate            # aplica no banco

# Abrir shell Python com contexto Django (útil para testar queries)
# python manage.py shell

# Exemplo de uso no shell:
# from intranet.models import Medico
# Medico.objects.all()              → lista todos os médicos
# Medico.objects.filter(ativo=True) → filtra apenas ativos
# Medico.objects.get(pk=1)          → busca pelo ID