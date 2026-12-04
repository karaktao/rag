import argparse

from .config import Settings
from .service import AnswerService, get_retriever
from .schemas import GenerationError


def main():
    parser = argparse.ArgumentParser(description="Warehouse mobile robot regulatory RAG")
    parser.add_argument("command", choices=["retrieve", "ask"])
    parser.add_argument("question")
    parser.add_argument("--profile", choices=["machinery", "extended"])
    parser.add_argument("--backend", choices=["ollama", "api"])
    parser.add_argument("--model")
    options = parser.parse_args()
    try:
        settings = Settings.from_env(options.profile, options.backend, options.model)
        if options.command == "retrieve":
            retriever = get_retriever(settings.profile, settings.top_k)
            hits = retriever.retrieve(options.question)
            print(f"{settings.profile}: {len(retriever.by_key)} provisions, {len(hits)} hits")
            for rank, hit in enumerate(hits, 1):
                clause = hit.clause
                print(f"{rank}. {clause.act_id} {clause.clause_id} | {hit.method} | {clause.source_url}")
        else:
            result = AnswerService(settings).answer(options.question)
            print(f"Status: {result.draft.status}")
            if result.draft.message:
                print(result.draft.message)
            for claim in result.draft.claims:
                print(f"- {claim.text} [{', '.join(claim.evidence_ids)}]")
            for gap in result.draft.missing_information:
                print(f"- Missing: {gap}")
            for item in result.evidence:
                clause = item.clause
                print(f"{item.id}: {clause.act_id} {clause.clause_id} ({clause.version_date}) {clause.source_url}")
    except (ValueError, GenerationError) as error:
        parser.exit(1, f"Error: {error}\n")


if __name__ == "__main__":
    main()
