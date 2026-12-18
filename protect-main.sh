#!/usr/bin/env bash
# Turn on "team rules" for main: changes only through a pull request,
# and the CI job "test" must pass before merging.
#
# Usage (inside the repo folder): ./protect-main.sh [owner/repo]
set -euo pipefail
REPO="${1:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}"

gh api -X POST "repos/$REPO/rulesets" --jq '"Ruleset created: " + .name' --input - <<'JSON'
{
  "name": "Protect main",
  "target": "branch",
  "enforcement": "active",
  "conditions": { "ref_name": { "include": ["~DEFAULT_BRANCH"], "exclude": [] } },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "pull_request",
      "parameters": {
        "required_approving_review_count": 0,
        "dismiss_stale_reviews_on_push": false,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": false } },
    { "type": "required_status_checks",
      "parameters": {
        "strict_required_status_checks_policy": false,
        "required_status_checks": [ { "context": "test" } ] } }
  ]
}
JSON
echo "main is protected on $REPO: see Settings → Rules → Rulesets"
