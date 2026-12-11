"""A CLI application for interacting with the Postcode API."""

from argparse import ArgumentParser
from postcode_functions import validate_postcode, get_postcode_for_location, get_postcode_completions, get_postcodes_details

def main():
    """Handles command line arguments and runs the application."""

    parser = ArgumentParser(description="Postcode search tool")
    parser.add_argument("--mode", "-m", choices=["validate","complete"], required=True)
    parser.add_argument("postcode", type=str)
    args = parser.parse_args()

    postcode = args.postcode.strip().upper()

    if args.mode == "validate":
        if validate_postcode(postcode):
            print(f"{postcode} is a valid postcode.")
        else:
            print(f"{postcode} is not a valid postcode.")

    elif args.mode == "complete":
        results = get_postcode_completions(postcode)

        if not results:
            print(f"No matches for {postcode}.")
        else:
            for result in results[:5]:
                print(result)



if __name__ == "__main__":
    main()