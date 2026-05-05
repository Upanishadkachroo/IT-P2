#include <iostream>
#include <queue>
#include <vector>
using namespace std;

typedef pair<int, int> pii;

void greedy(int start, vector<vector<int>>& graph, vector<int>& h) {
    priority_queue<pii, vector<pii>, greater<pii>> pq;
    vector<bool> visited(graph.size(), false);

    pq.push({h[start], start});

    while (!pq.empty()) {
        auto [heur, node] = pq.top();
        pq.pop();

        if (visited[node]) continue;
        visited[node] = true;

        cout << node << " ";

        for (int neighbor : graph[node]) {
            if (!visited[neighbor]) {
                pq.push({h[neighbor], neighbor});
            }
        }
    }
}

int main() {
    vector<vector<int>> graph = {
        {1, 2}, {3}, {4}, {}, {}
    };

    vector<int> h = {7, 6, 2, 1, 0};

    greedy(0, graph, h);
}