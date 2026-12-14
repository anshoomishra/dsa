# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        def search(arr,l,r,k):
            if l < r:
                mid = (l+r)//2
                print(mid,l,r)
                if arr[mid] == k:
                    return mid
                if arr[mid] > k:
                    return search(arr,l,mid,k)
                return search(arr,mid+1,r,k)
            return -1
        def build_tree(arr,l,r,i):
            if len(arr) == 1:
                return TreeNode(arr[0])
            mid = inorder[search(inorder,l,r,preorder[i])]
            root.left = build_tree(arr[:mid],l,mid,i+1)
            root.right = build_tree(arr[mid+1:],mid+1,r,i+1)
            return root
        return build_tree(inorder,0,len(inorder)-1,0)