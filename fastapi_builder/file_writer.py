import textwrap
def create_module_file(module_path, module_name):

    template = textwrap.dedent(f'''\
        from fastapi import APIRouter

        router = APIRouter(
            prefix="/{module_name}",
            tags=["{module_name}"]
        )


        @router.get("/")
        def {module_name}_home():
            return {{"message": "{module_name} module working"}}
        ''')

    with open(module_path, "w") as f:
        f.write(template)

def create_Home_module(module_path, module_name, backend_name):

    template = textwrap.dedent(f'''\
            from fastapi import APIRouter, Request
            from fastapi.templating import Jinja2Templates

            router = APIRouter(tags=["{module_name}"])

            templates = Jinja2Templates(directory="{backend_name}/template")


            @router.get("/")
            def home(request: Request):
                return templates.TemplateResponse(
                    "home.html",
                    {{"request": request}}
                )
''')

    with open(module_path, "w") as f:
        f.write(template)

def create_app_file(backend_name, modules):

    # create import line like:
    # from backend.modules import auth, home

    module_imports = ", ".join(modules)

    imports = f"from {backend_name}.modules import {module_imports}\n"


    # create router includes

    includes = ""

    for module in modules:
        includes += f"    app.include_router({module}.router)\n"


    template = f'''from fastapi import FastAPI
{imports}

def create_app():

    app = FastAPI(title="FastAPI Project")

{includes}

    return app
'''

    with open(f"{backend_name}/app_create.py", "w") as f:
        f.write(template)

def create_run_file(backend_name):

    template = textwrap.dedent(f"""\
    import uvicorn
    from {backend_name}.app_create import create_app

    app = create_app()

    if __name__ == "__main__":
        uvicorn.run("run:app", host="0.0.0.0", port=8000, reload=True)
    """)

    with open("run.py", "w") as f:
        f.write(template)



def create_home_html(path):

    html_template = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Welcome</title>

<style>
body{
height:100vh;
display:flex;
justify-content:center;
align-items:center;
background:linear-gradient(135deg,#667eea,#764ba2);
font-family:Arial;
}

.container{
text-align:center;
background:white;
padding:50px;
border-radius:20px;
box-shadow:0 20px 40px rgba(0,0,0,0.2);
}

.btn{
padding:15px 30px;
margin:10px;
font-size:18px;
border:none;
border-radius:10px;
background:linear-gradient(135deg,#ff7e5f,#feb47b);
color:white;
cursor:pointer;
}
</style>
</head>

<body>

<div class="container">
<h1>🚀 Welcome to Your API</h1>
<p>Click below to explore API documentation</p>

<button class="btn" onclick="goToDocs()">Open Docs</button>
</div>

<script>

function goToDocs(){
window.location.href="/docs";
}

function goToGraphQl(){
window.location.href="/graphql";
}

</script>

</body>
</html>
"""

    with open(path, "w") as f:
        f.write(html_template)