package owner

import future.keywords.if
import future.keywords.in

# Require all IAM roles to have an "owner" tag.
deny[msg] {
    input.type == "aws:iam/role:Role"
    not input.tags.owner
    msg := sprintf("IAM role '%s' must have an 'owner' tag", [input.__name])
}
