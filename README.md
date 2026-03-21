# wsBackend-Fabrica26.1# 🐱‍👤 Pokedex Django

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)  
[![Django](https://img.shields.io/badge/django-4.x-green)](https://www.djangoproject.com/)  
[![Bootstrap](https://img.shields.io/badge/bootstrap-5.3-purple)](https://getbootstrap.com/)

Um sistema web simples para **gerenciar Pokémon e Treinadores** usando Django e Bootstrap 5.  
Permite criar, visualizar, atualizar e excluir Pokémon e Treinadores em uma interface moderna e responsiva.

---

## 📌 Funcionalidades

| Recursos                           | Pokémon | Treinadores |
|------------------------------------|---------|-------------|
| Listar                             |   ✅   |      ✅     |
| Criar                              |   ✅   |      ✅     |
| Editar                             |   ✅   |      ✅     |
| Excluir                            |   ✅   |      ✅     |
| Layout responsivo (Bootstrap 5)    |   ✅   |      ✅     |
| Navbar e footer modernos           |   ✅   |      ✅     |
| Validação de formulários do Django |   ✅   |      ✅     |

---

## 🛠 Tecnologias utilizadas

- **Python 3.x**  
- **Django 4.x**  
- **Bootstrap 5** (via CDN)  
- HTML5 / CSS3 / Django Templates  

---

## 🚀 Como rodar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seuusuario/pokedex-django.git
cd pokedex-django
2. Crie e ative um ambiente virtual
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
3. Instale as dependências
pip install -r requirements.txt
4. Faça as migrações
python manage.py makemigrations
python manage.py migrate
5. Crie um superusuário (opcional)
python manage.py createsuperuser
6. Rode o servidor
python manage.py runserver

Acesse http://127.0.0.1:8000/ no navegador.