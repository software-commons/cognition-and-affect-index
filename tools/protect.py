"""Create or audit an index ruleset. Never replace existing protection."""
import argparse
import json
import re
import subprocess


def api(path, body=None):
    command = ["gh", "api", path]
    if body is not None:
        command.extend(["--method", "POST", "--input", "-"])
    result = subprocess.run(command, input=json.dumps(body) if body else None,
                            capture_output=True, text=True, check=True)
    return json.loads(result.stdout)


def desired(domain):
    contexts = ["Evidence / SCES validation", domain]
    return {
        "name": "Protected index main", "target": "branch", "enforcement": "active",
        "bypass_actors": [],
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "rules": [
            {"type": "deletion"}, {"type": "non_fast_forward"},
            {"type": "pull_request", "parameters": {
                "allowed_merge_methods": ["merge"],
                "dismiss_stale_reviews_on_push": True,
                "require_code_owner_review": False,
                "require_last_push_approval": False,
                "required_approving_review_count": 0,
                "required_review_thread_resolution": True}},
            {"type": "required_status_checks", "parameters": {
                "do_not_enforce_on_create": False, "strict_required_status_checks_policy": True,
                "required_status_checks": [{"context": name, "integration_id": 15368}
                                           for name in contexts]}}
        ]}


def verify(actual, expected):
    for key in ("name", "target", "enforcement", "bypass_actors", "conditions"):
        if actual.get(key) != expected[key]:
            raise ValueError(f"ruleset drift in {key}")
    rules = {rule["type"]: rule.get("parameters", {}) for rule in actual["rules"]}
    for rule in expected["rules"]:
        params = rules[rule["type"]]
        for key, value in rule.get("parameters", {}).items():
            if key == "required_status_checks":
                if not all(check in params[key] for check in value):
                    raise ValueError("missing required Actions check")
            elif params.get(key) != value:
                raise ValueError(f"review required for changed {key}")


def apply(repo, repository_id, domain, create=False):
    if not re.fullmatch(r"software-commons/[a-z0-9-]+-index", repo):
        raise ValueError("expected a Software Commons index")
    path = f"repos/{repo}"
    info = api(path)
    if (info["id"], info["full_name"], info["default_branch"]) != (repository_id, repo, "main"):
        raise ValueError("unexpected repository identity")
    expected = desired(domain)
    existing = api(path + "/rulesets?per_page=100")
    found = [item for item in existing if item["name"] == expected["name"]]
    if not existing and create:
        if api(path + "/branches/main")["protected"]:
            raise ValueError("review existing branch controls first")
        found = [api(path + "/rulesets", expected)]
    if len(found) != 1:
        raise ValueError("expected exactly one matching ruleset, no replacement attempted")
    current = api(f"{path}/rulesets/{found[0]['id']}")
    verify(current, expected)
    return current["id"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--create", action="store_true", help="bootstrap only an unprotected repository")
    args = parser.parse_args()
    print(apply("software-commons/cognition-and-affect-index", 1515941086,
                "Cognition and affect validation", args.create))
