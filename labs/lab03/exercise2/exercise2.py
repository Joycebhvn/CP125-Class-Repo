# Lab 03 Exercise 2: Subway Station Hop Counter
def find_station(stations, station_name):
    for i in range (len(stations)):
        if stations[i] == station_name:
            return i
    return -1     

def count_stops(stations, station_start, station_end):
    start = find_station(stations, station_start)
    end = find_station(stations, station_end)
    if start == -1 or end == -1:
        return -1
    return (end - start)