import boto3

ec2 = boto3.resource('ec2')


def create_security_group(ec2,vpc_id,group_name,des):
    security_group=ec2.create_security_group(
        VpcId=vpc_id,
        GroupName=group_name,
        Description=des,
        TagSpecifications=[
            {
                'ResourceType':'security-group',
                'Tags':[
                    {
                        'Key':'Name',
                        'Value':'python-sg'
                    }
                ]

            }
        ]
    )
    print("security group created successfully with name " + group_name)
vpc_id = list(ec2.vpcs.all())[0].id
print(vpc_id)
create_security_group(ec2,vpc_id,'python-sg','sg for python')