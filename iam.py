import boto3

iam = boto3.client('iam')

def create_iamUser(iam,user_name):
    iam.create_user(
        UserName=user_name
    )
    print("created iam user")
def create_group(iam,group_name):
    iam.create_group(
        GroupName=group_name
    )
    print("created iam group")
def add_iamuser_toGroup(iam,group_name,user_name):
    iam.add_user_to_group(
        GroupName=group_name,
        UserName=user_name
    )
    print("added user")
def create_policy(iam,policy_name,policy_doc):
    iam.create_policy(
        PolicyName=policy_name,
        PolicyDocument=policy_doc
    )
    print("created policy")

def attach_policy_to_group(iam,policy_arn,group_name):
    iam.attach_group_policy(
        PolicyArn = policy_arn,
        GroupName=group_name
    )
    print("attched policy")

#create_iamUser(iam,'python_user')
#create_group(iam,'python_group')
create_policy(
    iam,
    'my_python_policy',
    '''{
    "Version": "2012-10-17",
    "Statement":[
        {
            "Effect":"Allow",
            "Action":"ec2:",
            "Resource":"*"
        }]
    }'''


)
# add_iamuser_toGroup(iam,'python_group','python_user')

# attach_policy_to_group(iam,'arn:aws:iam::aws:policy/AmazonEC2FullAccess','python_group')

