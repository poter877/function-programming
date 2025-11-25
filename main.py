import datetime


def main():
    print("Hello from function-programming!")
    a = "hello from function-programming! " .capitalize()
    f"```\n"
    {}.setdefault
    "".sp
    c = {}.copy()
    c.setdefault()
    [].copy()
if __name__ == "__main__":
    main()
def restore_documents(originals, backups):
    return set(filter(lambda x : not x.isdigit(),
                      list(map(lambda x : x.upper(), originals)) + 
                      list( map(lambda x : x.upper(), backups))))
def sort_dates(dates):
    dates.sort()
    return dates

def parse(dates:str):
    month,day,year = dates.split("-")
    return year + month + day