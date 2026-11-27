import numpy as np
import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt

results = pd.read_csv('results.csv', header=0, names=[
    'resultId', 'raceId', 'driverId', 'constructorId', 'number', 'grid',
    'position', 'positionText', 'positionOrder', 'points', 'laps', 'time',
    'milliseconds', 'fastestLap', 'rank', 'fastestLapTime', 'fastestLapSpeed',
    'statusId'])

races = pd.read_csv('races.csv', header=0, names=[
    'raceId', 'year', 'round', 'circuitId', 'name', 'date', 'time', 'url'])

drivers = pd.read_csv('drivers.csv', header=0, names=[
    'driverId', 'driverRef', 'number', 'code', 'forename', 'surname',
    'dob', 'nationality', 'url'])

constructors = pd.read_csv('constructors.csv', header=0, names=[
    'constructorId', 'constructorRef', 'name', 'nationality', 'url'])


