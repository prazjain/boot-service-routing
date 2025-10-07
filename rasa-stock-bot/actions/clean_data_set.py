import pandas as pd
import csv
import os
import re


def clean():
    '''
    This method is one place which will list all data files to be cleaned
    '''
    cleanup("nasdaq-listed.csv")
    cleanup("nyse-listed.csv")


def cleanup(file_name):
    '''
    This method reads public nasdaq and nyse data and cleans up company name
    to allow better lookup when user enters a company name
    The data set is saved again with cleaned up name and stock symbol
    '''
    print(f"Current working dir: {os.getcwd()}")
    with open('stopwords.csv', mode='r') as stopwords_csv_file:
        lines = stopwords_csv_file.readlines()
        lines = ["\\b{}\\b".format(element) for element in lines]
        stopwords = "|".join(lines)
        stopwords = re.sub('\n','', stopwords)
        stopwords = "\\b[0-9']+\\b|\$|\\b\&\\b|%|\.|\(|\)|\,|{}".format(stopwords)

    with open(file_name, mode='r') as input_csv_file:
        csv_reader = csv.reader(input_csv_file, delimiter=',')
        with open('clean_' + file_name, mode='w') as csv_file:
            writer = csv.writer(csv_file, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
            writer.writerow(["symbol", "company_name"])
            for row in csv_reader:
                symbol = row[0]
                company_name = row[1]
                company_name = re.sub(stopwords, "", company_name)
                company_name = " ".join(company_name.split())
                writer.writerow([symbol, company_name])
    print('Now extract company name data from cleaned yaml file')


def lookupByExchange(key, exchange):
    '''
    This method looks up given key (compan name) in a particular exchange's listing
    and returns company symbol
    '''
    data = pd.read_csv(exchange)
    key_first_token = "\\b{}\\b".format(key.split()[0])
    key = "\\b{}\\b".format(key)
    res = data.query(
        'company_name.str.contains(@key, case=False) or company_name.str.contains(@key_first_token, case=False)')
    if (len(res) == 0):
        return ""
    return res["symbol"].iloc[0]


def lookup(key):
    '''
    This method checks
    '''
    result = lookupByExchange(key, 'clean_nasdaq-listed.csv')
    if not result:
        result = lookupByExchange(key, 'clean_nyse-listed.csv')

    return result


if __name__ == "__main__":
    clean()
    res = lookup("APple")
    print(res)