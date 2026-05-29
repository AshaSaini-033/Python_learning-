import shutil
import datetime
import os 


def backup_file(source,destination):
   today = datetime.date.today()
   backup_file_name = os.path.join(destination,
                                   f"backup {today}"
                                   ) #dest ke andar file banani hai   
   shutil.make_archive(backup_file_name, 'gztar', source)

source = r"C:\Users\ashas\OneDrive\Desktop\python learning for devops"
destination = r"C:\Users\ashas\OneDrive\Desktop\python learning for devops\backups"
backup_file(source,destination)