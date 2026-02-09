import pulumi
import pulumi_aws as aws

# Create an IAM role WITHOUT the required "owner" tag — should be caught by policy.
role_no_owner = aws.iam.Role(
    "role-no-owner",
    assume_role_policy="""{
        "Version": "2012-10-17",
        "Statement": [{
            "Action": "sts:AssumeRole",
            "Principal": {"Service": "lambda.amazonaws.com"},
            "Effect": "Allow"
        }]
    }""",
    tags={"Environment": "dev"},
)

# Create an IAM role WITH the required "owner" tag — should pass policy.
role_with_owner = aws.iam.Role(
    "role-with-owner",
    assume_role_policy="""{
        "Version": "2012-10-17",
        "Statement": [{
            "Action": "sts:AssumeRole",
            "Principal": {"Service": "lambda.amazonaws.com"},
            "Effect": "Allow"
        }]
    }""",
    tags={"Environment": "dev", "owner": "platform-team"},
)

pulumi.export("role_no_owner_arn", role_no_owner.arn)
pulumi.export("role_with_owner_arn", role_with_owner.arn)
