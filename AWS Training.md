**Module 1**





**Module 2** 				**Oct 27th**

Authentication and Authorization

IAM

Root User \& IAM User \& Federated account

Policies - AWS managed and Customer Managed Policies and Inline policies

CLI Demonstration

Bucket creation and attaching policies and privileges to bucket

Policy generator and creating customer managed policies

IAM groups -  User groups - auditor, finance, IT team,

IAM security group access advisor

AWS cloud shell

Access advisor



IAM Role 				**Oct 28th**

Cross Account Access

Granting permissions to IAM Role and attaching policies to Roles.

Trust relationship policy

Trust entity - IAM User

STS - Secutity Access Tokens

IAM Access Analyzer

&#x09;Analysis -> Principal, Internal and External



**Module 3 				Oct 29th**

1. EC2 : https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/concepts.html
2. Launching Linus AWS EC2 instances
3. Connect EC2 instance via Putty
4. Converting .pem file in .ppk file using puttygen
5. Connect Linux Ec2 instance via Instance connect
6. https://ip-ranges.amazonaws.com/ip-ranges.json
7. Security group
8. User data
9. Elastic Ip



Module 4				Oct 30th

1. Launch EC2 instance
2. Check metadata
3. IMDVs1 VS IMDVs2

   1. IMDSv1
   2. •curl http://169.254.169.254/latest/meta-data/instance-id•
   3. IMDSv2
   4. •TOKEN=$(curl -s -X PUT "http://169.254.169.254/latest/api/token" \\
   5. •-H "X-aws-ec2-metadata-token-ttl-seconds: 21600") \&\& \\
   6. •curl -H "X-aws-ec2-metadata-token: $TOKEN" \\
   7. •http://169.254.169.254/latest/meta-data/
   8. Without the token, metadata cannot be accessed.
4. AMI
5. Instance Tenancy

   1. Shared tenancy
   2. Dedicated Instance
   3. Dedicated Host
6. AWS Service quota
7. Amazon EC2 pricing models



Module 4 		Nov 3rd 





Module 5		Nov 4th 

1. How to create a s3 bucket
2. Bucket creation
3. Object 
4. Bucket policies
5. there are 4 policies
6. s3 durability and availability
7. Amazon s3 security access
8. encryption
9. AWS KMS--Key management service--This manages the encryption keys.





Module 6 		Nov 5th

https://s3-accelerate-speedtest.s3-accelerate.amazonaws.com/en/accelerate-speed-comparsion.html 











