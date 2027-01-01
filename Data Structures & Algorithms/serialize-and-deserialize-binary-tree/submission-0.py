from collections import deque

class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return 'N'
        queue = deque([root])
        res = []

        while queue:
            node = queue.popleft()
            if node:
                res.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                res.append("N")

        return ",".join(res)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == 'N':
            return None
            
        # 1. On découpe proprement sur les virgules
        vals = data.split(",")
        
        # 2. On crée la racine et on initialise la file
        root = TreeNode(int(vals[0]))
        queue = deque([root])
        i = 1  # Pointeur sur le prochain élément de vals
        
        # 3. On rattache les enfants gauche et droit au fur et à mesure
        while queue and i < len(vals):
            node = queue.popleft()
            
            # Enfant gauche
            if vals[i] != "N":
                node.left = TreeNode(int(vals[i]))
                queue.append(node.left)
            i += 1
            
            # Enfant droit
            if i < len(vals) and vals[i] != "N":
                node.right = TreeNode(int(vals[i]))
                queue.append(node.right)
            i += 1
            
        return root
