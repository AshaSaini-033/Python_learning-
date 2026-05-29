import subprocess

def terraform_init(command):

    process = subprocess.run(
        command,
        shell=True,
        
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    print(process.stdout)
    print(process.stderr)

directory = r"C:\Users\ashas\OneDrive\Desktop\python learning for devops\terra_automate\Wanderlust-Mega-Project\terraform"

command = f'terraform -chdir="{directory}" init'
command = f'terraform -chdir="{directory}" plan'

print(command)

terraform_init(command)