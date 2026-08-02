p_rain = float(input("Enter probability of rain: "))
p_traffic_given_rain = float(input("Enter probability of traffic given rain: "))

joint = p_rain * p_traffic_given_rain

print("P(Rain and Traffic) =", round(joint,3))