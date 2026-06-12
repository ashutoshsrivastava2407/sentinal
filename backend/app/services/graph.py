import networkx as nx
from datetime import datetime, timedelta

class GraphService:
    def __init__(self):
        # In-memory graph for real-time analysis
        # Nodes: UserID, IP, DeviceID
        # Edges: shared_ip, shared_device, interaction
        self.G = nx.Graph()

    def update_graph(self, user_id: str, ip: str, device: str):
        """
        Update graph with new user activity.
        Connect User -> IP and User -> Device.
        """
        # Add Nodes
        self.G.add_node(user_id, type="user", last_seen=datetime.utcnow())
        self.G.add_node(ip, type="ip")
        self.G.add_node(device, type="device")

        # Add Edges
        self.G.add_edge(user_id, ip, relation="used_ip")
        self.G.add_edge(user_id, device, relation="used_device")

    def detect_connected_components(self, user_id: str):
        """
        Find invalid connected components (e.g. Sybil clusters).
        """
        if user_id not in self.G:
            return {}
        
        # Get component containing the user
        component = nx.node_connected_component(self.G, user_id)
        
        # Simple heuristic: If component size is large (>10 users), it's suspicious
        users_in_cluster = [n for n in component if self.G.nodes[n].get("type") == "user"]
        
        return {
            "cluster_size": len(component),
            "user_count": len(users_in_cluster),
            "users": users_in_cluster,
            "suspicious": len(users_in_cluster) > 5 # Arbitrary threshold for demo
        }

# Global singleton
graph_service = GraphService()
