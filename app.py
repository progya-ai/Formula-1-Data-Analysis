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


df = pd.merge(results, races[['raceId', 'year', 'name', 'round']], on = 'raceId', how = 'left')
df = pd.merge(df, drivers[['driverId', 'driverRef', 'nationality']], on = 'driverId', how = 'left')
df = pd.merge(df, constructors[['constructorId', 'name', 'nationality']], on = 'constructorId', how = 'left')

df.drop(['number', 'position', 'positionText', 'laps', 'fastestLap', 'statusId', 'resultId',
         'raceId', 'driverId', 'constructorId'], axis=1, inplace=True)

df.rename(columns={'rank': 'fastest_lap_rank', 'name_x': 'gp_name', 'nationality_x': 'driver_nationality',
                   'name_y': 'constructor_name', 'nationality_y': 'constructor_nationality',
                   'driverRef': 'driver', 'positionOrder': 'position_order',
                   'fastestLapTime': 'fastest_lap_time', 'fastestLapSpeed': 'fastest_lap_speed'}, inplace=True)

df = df[['year', 'gp_name', 'round', 'driver', 'constructor_name', 'grid', 'position_order', 'points',
         'time', 'milliseconds', 'fastest_lap_rank', 'fastest_lap_time', 'fastest_lap_speed',
         'driver_nationality', 'constructor_nationality']]

df = df[df['year'] != 2021]

df = df.sort_values(by=['year', 'round', 'position_order'], ascending=[False, True, True])

for col in ['time', 'milliseconds', 'fastest_lap_rank', 'fastest_lap_time', 'fastest_lap_speed']:
    df[col] = df[col].replace('\\N', np.nan)

for col in ['fastest_lap_speed', 'fastest_lap_rank', 'milliseconds']:
    df[col] = df[col].astype(float)

df.reset_index(drop=True, inplace=True)

print(df.shape)

print(df.info())

print(df.head(10))