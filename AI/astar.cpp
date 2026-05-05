#include <iostream>
#include <queue>
#include <vector>
using namespace std;

typedef pair<int, int> pii;

void astar(int start, int goal, vector<vector<pii>>& graph, vector<int>& h) {
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    vector<int> g(graph.size(), 1e9);

    pq.push({h[start], start});
    g[start] = 0;

    while (!pq.empty()) {
        auto [f, node] = pq.top();
        pq.pop();

        if (node == goal) {
            cout << "Goal reached\n";
            return;
        }

        for (auto [next, weight] : graph[node]) {
            int new_g = g[node] + weight;

            if (new_g < g[next]) {
                g[next] = new_g;
                pq.push({new_g + h[next], next});
            }
        }
    }
}

int main() {
    int n = 4;
    vector<vector<pii>> graph(n);

    graph[0].push_back({1, 1});
    graph[0].push_back({2, 4});
    graph[1].push_back({3, 2});
    graph[2].push_back({3, 1});

    vector<int> h = {3, 2, 1, 0};

    astar(0, 3, graph, h);
}