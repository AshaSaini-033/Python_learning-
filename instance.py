import boto3

ec2 = boto3.resource('ec2')

def show_ec2_resources(ec2):
    for instance in ec2.instances.all():
        print(instance.id,instance.state)
def create_instance(ec2,instance_type,region,key_pair):
    ec2.create_instances(
        ImageId='ami-07a00cf47dbbc844c',
        InstanceType= instance_type,
        KeyName = key_pair,
        MinCount =1,
        MaxCount =1,
       

    )
    print("ec2 created successfully")
vpc_id = list(ec2.vpcs.all())[0].id



create_instance(ec2,'t3.micro','ap-south-1','My-keypair')


