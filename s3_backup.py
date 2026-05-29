import boto3

s3 = boto3.resource('s3')

def show_bucket(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)
def create_bucket(s3):
    s3.create_bucket(Bucket="python-for-devops-hiii",
                     CreateBucketConfiguration={
                         'LocationConstraint':'ap-south-1'
                     },)
    print("bucket creatrd")
#create_bucket(s3)
show_bucket(s3)
def upload_backup(s3,file_name,key):
    data = open(file_name,'rb')
    s3.Bucket("python-for-devops-hiii").put_object(Key=key,Body=data)
    print("backup uploaded")
file_name = r"C:\Users\ashas\OneDrive\Desktop\python learning for devops\backups\backup 2026-05-29.tar.gz"
upload_backup(s3,file_name,"my_backup.tar.gz")