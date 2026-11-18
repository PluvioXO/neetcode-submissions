class UndergroundSystem:
    def __init__(self):
        self.ids = {} # id: (station, t)
        self.trips = {} # (startStation, endStation): [sum(trips), mag(trips)]
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.ids[id] = (stationName, t)
    def checkOut(self, id: int, stationName: str, t: int) -> None:
        startStation, timeTaken = self.ids[id]
        timeTaken = t - timeTaken
        if (startStation, stationName) not in self.trips:
            self.trips[(startStation, stationName)] = [0, 0]
        prevSum, prevNum = self.trips[(startStation, stationName)]
        self.trips[(startStation, stationName)] = [prevSum+timeTaken, prevNum + 1]
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, num = self.trips[(startStation, endStation)]
        return total/num
