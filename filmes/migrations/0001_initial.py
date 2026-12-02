# Migration inicial: cria a tabela Filme no banco SQLite.
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Filme",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("titulo", models.CharField(max_length=100)),
                ("genero", models.CharField(max_length=50)),
                ("ano", models.IntegerField()),
                ("assistido", models.BooleanField(default=False)),
            ],
        ),
    ]
