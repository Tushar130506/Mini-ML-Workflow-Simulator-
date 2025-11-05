class SimpleMode:
    def __init__(self):
        self.avg=0

    def train(self, data):
        self.avg = sum(data)/len(data)
        print(f"Average: {self.avg}")

    def predict(self,x):
        if x > self.avg:
            return "Positive"
        else:
            return "Negative"        

