import unittest
from blocktypes import BlockType, block_to_block_type

class test(unittest.TestCase):
    def test1(self):
        block = "#### heading" 
        
        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type, 
            BlockType.HEADING
        )

    def test2(self):
        block = "####### wrong heading"

        block_type = block_to_block_type(block)
        self.assertNotEqual(
            block_type,
            BlockType.HEADING
        )

    def test3(self):
        block = "```\n code```"

        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type,
            BlockType.CODE
        )

    def test4(self):
        block = "> quote\n>quote2"

        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type,
            BlockType.QUOTE
        )
    
    def test5(self):
        block = "- un\n- ord\n- erd\n- list"

        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type,
            BlockType.UNORDERED_LIST
        )

    def test6(self):
        block = "1. ord\n2. ered\n3. list"

        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type,
            BlockType.ORDERED_LIST
        )
    
    def test7(self):
        block = "5. not\n1. ord\n2. ered\n3. list"

        block_type = block_to_block_type(block)
        self.assertNotEqual(
            block_type,
            BlockType.ORDERED_LIST
        )
    
    def test8(self):
        block = "paragraph"

        block_type = block_to_block_type(block)
        self.assertEqual(
            block_type,
            BlockType.PARAGRAPH
        )

if __name__ == "__main__":
    unittest.main()