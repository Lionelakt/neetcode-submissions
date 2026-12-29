class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
            
        diameter = 0
        # Dictionnaire pour stocker la hauteur de chaque nœud (None vaut 0)
        heights = {None: 0} 
        
        # La pile contient (noeud, deja_visite_ses_enfants)
        stack = [(root, False)]
        
        while stack:
            node, visited = stack.pop()
            
            if not visited:
                # 1. PHASE DESCENDANTE (Top-Down)
                # On remet le nœud dans la pile avec True : on le traitera en remontant
                stack.append((node, True))
                
                # On empile ses enfants pour aller les explorer d'abord
                if node.right:
                    stack.append((node.right, False))
                if node.left:
                    stack.append((node.left, False))
            else:
                # 2. PHASE MONTANTE (Bottom-Up)
                # Ses enfants ont forcément déjà été traités et sont dans 'heights'
                left_h = heights[node.left]
                right_h = heights[node.right]
                
                # On met à jour le diamètre et on sauvegarde la hauteur de ce nœud
                diameter = max(diameter, left_h + right_h)
                heights[node] = 1 + max(left_h, right_h)
                
        return diameter
