from Workers.WikiWorker import WikiWorker

def main():
    wiki_worker = WikiWorker()
    count = 0
    for company in wiki_worker.get_sp_500_companies():
        print(company)
        count+=1
    print(f"Total companies fetched: {count}")


if __name__ == "__main__":
    main()