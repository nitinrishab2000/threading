from Workers.WikiWorker import WikiWorker
from Workers.YahooFinancePriceWorker import YahooFinancePriceWorker
import time

def main():

    current_time = time.time()

    wiki_worker = WikiWorker()
    count = 0
    current_worker = []
    for company in wiki_worker.get_sp_500_companies():
        yahooFinancePriceWorker = YahooFinancePriceWorker(company)
        count += 1
        current_worker.append(yahooFinancePriceWorker)
    print(f"Total companies fetched: {count}")

    for worker in current_worker:
        worker.join()
    
    print(f'Total time taken: {time.time() - current_time} seconds')

if __name__ == "__main__":
    main()