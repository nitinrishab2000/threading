from Workers.WikiWorker import WikiWorker

def main():
    wiki_worker = WikiWorker()
    for company in wiki_worker.get_sp_500_companies():
        print(company)


if __name__ == "__main__":
    main()