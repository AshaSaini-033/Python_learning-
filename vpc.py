import boto3

ec2 = boto3.resource('ec2')

def create_vpc(ec2,cidr_block):
    vpc = ec2.create_vpc(
        CidrBlock=cidr_block,
        TagSpecifications=[
            {
                'ResourceType':'vpc',
                'Tags':[
                    {
                        'Key':'Name',
                        'Value':'python-vpc'
                    }
                ]
            }
        ]
    )
    print('vpc created successfully')
create_vpc(ec2,'10.0.0.0/16')