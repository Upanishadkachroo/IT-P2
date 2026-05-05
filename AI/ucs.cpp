#include<bits/stdc++.h>
using namespace std;

typedef pair<int, int> pii;

void ucs(int start, vector<vector<pii>> &graph, int n){
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    vector<int> cost(n, 1e9);

    pq.push({0, start});
    cost[start]=0;

    while(!pq.empty()){
        auto [c, node]=pq.top();
        pq.pop();

        cout<<"Nodel: "<<node<<"Cost: "<<c<<endl;

        for(auto [next, weight] : graph[node]){
            if(cost[next] > c + weight){
                cost[next]=c + weight;
                pq.push({cost[next], next});
            }
        }
    }
}

int main(){
    int n=4;
    vector<vector<pii>> graph(n);

    graph[0].push_back({1, 2});
    graph[0].push_back({2, 4});
    graph[1].push_back({3, 1});

    ucs(0, graph, n);
}