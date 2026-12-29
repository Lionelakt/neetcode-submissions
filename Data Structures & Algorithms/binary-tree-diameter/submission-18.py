# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree_topdowniteratif_ON2(self, root: Optional[TreeNode]) -> int:
        # idea: a longest path in a binary tree always go from a node with kid to a node
        # with no kid (leaf to leaf) : otherwise we could always have a longer path.
        # we are going to use this property
        # we're starting from each node of treeas a root, run a dfs on his childrenand sum the max depths
        # of the children (+2 to count for the edges of the first generation) 
        def maxdepth(node):
            if node is None:
                return 0
            max_depth = 1
            stack = [(node, max_depth)]
            
            while stack:
                visit, depth = stack.pop()
                if visit.left:
                    stack.append((visit.left,depth+1))
                    max_depth = max(max_depth,depth+1)
                if visit.right:
                    stack.append((visit.right,depth+1))
                    max_depth = max(max_depth,depth+1)
            return max_depth
        
        diameter = 0
        if root is None:
            return diameter
        
        stack = [root]

        while stack:
            node = stack.pop()
            d = 0
            if node.left:
                dg = (maxdepth(node.left) - 1)
                d = d + dg + 1
                stack.append(node.left)
                
            if node.right:
                dr = (maxdepth(node.right) - 1)
                d = d + dr + 1
                stack.append(node.right)

            diameter = max(diameter, d)
        return diameter
            
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #bottom up recursif
        #se fait naturellement: pour traiter unnoeud on suppose qu'on sait déjà traiter ses enfants
        #et on gère le cas limite de l'enfant inexistant
        #plus naturel ici où l'idée est de définir un diamètre en partant du bas
        self.diameter = 0
        def dfs(node):
            if not node:
                return 0
            left = dfs(node.left)
            right = dfs(node.right)
            self.diameter = max(self.diameter, left+right)
            return 1 + max(left, right)
        max_depth = dfs(root)
        return self.diameter

    def diameterOfBinaryTreebottomupiteratif(self, root: Optional[TreeNode]) -> int:
        # l'idée d'un bottum up en itératif: pour aller du bas vers le haut il,
        # il faut déjà descendre puis remonter; visited permet de savoir si on
        # descend ou si on remonte; pour traiter les enfants avant les parents
        # on utilise une LIFO (pile, stack, liste): on met les noeuds non visités
        # et on les marque désormais visités, puis les enfants par dessus;
        # on utilise un dico pour les valeurs déjà traités et sauvegarder les calculs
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





































        