class Company:
    def __init__(self, name, workers):
        self.name = name
        self.__workers = workers

    @property
    def workers(self):
        return self.__workers


    @workers.setter
    def workers(self, new_workers):
        self.__workers = new_workers


c1 = Company("Google", 150000)

res = c1.workers
print(res)

c1.workers = 200000
print(c1.workers)
