# pulumi-policy-opa repro: input.type is undefined

Reproduces a bug in [pulumi-policy-opa](https://github.com/pulumi/pulumi-policy-opa)
where OPA rules that gate on `input.type` silently produce zero violations.

## The bug

`analyzer.go` passes only `r.Properties.Mappable()` to OPA as input.
This map contains the resource's own properties (e.g. `tags`, `assumeRolePolicy`)
but **not** the resource metadata (`type`, `name`, `urn`).

Since OPA treats access to an undefined field as `undefined` (not an error),
any rule body containing `input.type == "..."` silently fails and produces
no violations.

The existing unit tests mask this because test fixtures manually include
`type` and `__name` in the JSON.

## Structure

```
app/             # Pulumi Python program creating two IAM roles
  __main__.py    #   - role-no-owner   (missing owner tag, should violate)
                 #   - role-with-owner (has owner tag, should pass)
policies/        # OPA policy pack
  owner_tag.rego #   deny rule requiring "owner" tag on IAM roles
```

## Steps to reproduce

```bash
# Install the plugin (unpatched)
pulumi plugin install analyzer policy-opa v0.1.0

# Set up the app
cd app
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
pulumi stack init dev
pulumi config set aws:region us-east-1

# Run preview with policy — expect violations, get none
pulumi preview --policy-pack=../policies
```

**Expected:** `role-no-owner` triggers a mandatory violation.
**Actual:** Policy passes with zero violations (green checkmark).
