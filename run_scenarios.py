"""Run sample traffic congestion scenarios."""
from route_planner import sample_network
from traffic_analysis import compare_routes

if __name__=="__main__":
    graph=sample_network()
    scenarios=[
      ("Market-Mall + Mall-Airport",[("Market","Mall"),("Mall","Airport")]),
      ("Library-Park",[("Library","Park")]),
      ("Park-Market",[("Park","Market")]),
      ("Park-Museum",[("Park","Museum")])]
    for label,roads in scenarios:
        result=compare_routes(graph,"Library","Airport",roads,factor=3)
        p0,c0=result["original"]; p1,c1=result["congested"]
        print(f"{label}: {c0} -> {c1}; delta={result['delta']}; rerouted={result['rerouted']}")
        print(" "," -> ".join(p0),"=>"," -> ".join(p1))
