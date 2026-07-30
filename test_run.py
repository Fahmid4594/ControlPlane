import asyncio
import json
from app.connectors.github import GitHubConnector
from app.connectors.normalizer import normalize_github_data


def main ():

    connector = GitHubConnector(owner="Fahmid4594",repo="azure-storage-iac-policy-as-code-guardrail" )



    print("Fetching raw evidence from Github...")
    raw_data = asyncio.run(connector.collect())


    print(json.dumps(raw_data, indent=2))

    with open("raw_github_output.json", "w") as f:
        json.dump(raw_data, f, indent=2)


    print("\n Raw data saved to raw_github_ouput.json")
    print("\nRunning normalizer...")

    normalized_evidence = normalize_github_data(raw_data)

    print("\n--- NORMALIZED EVIDENCE ---")
    print(normalized_evidence.model_dump_json(indent=2))


if __name__ == "__main__":
    main()