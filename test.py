import unittest
from gilded_rose import *

class TestGildedRose(unittest.TestCase):
    def setUp(self):
        self.rose = GildedRose([])

    def test_test(self):
        self.assertIsNotNone(self.rose)

    def test_quality_degrades(self):
        items = [
          Item(name="+5 Dexterity Vest", sell_in=10, quality=20)
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,19)

    def test_quality_degrades_faster_after_sell_in(self):
        items = [
          Item(name="+5 Dexterity Vest", sell_in=0, quality=20)
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,18)

    def test_sell_in_goes_below_zero(self):
        items = [
          Item(name="+5 Dexterity Vest", sell_in=0, quality=20)
        ]
        self.assertEqual(items[0].sell_in,0)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].sell_in,-1)

    def test_sell_in_sulfuras_is_static(self):
        items = [
          Item(name="Sulfuras, Hand of Ragnaros", sell_in=0, quality=80),
        ]
        self.assertEqual(items[0].sell_in,0)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].sell_in,0)

    def test_quality_is_never_negative(self):
        items = [
          Item(name="+5 Dexterity Vest", sell_in=10, quality=0)
        ]
        self.assertEqual(items[0].quality,0)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,0)

    def test_quality_is_never_negative_conjured_mana(self):
        items = [
          Item(name="Conjured Mana Cake", sell_in=3, quality=1)
        ]
        self.assertEqual(items[0].quality,1)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,0)

    
    def test_quality_of_brie_increases(self):
        items = [
          Item(name="Aged Brie", sell_in=2, quality=0),
        ]
        self.assertEqual(items[0].quality,0)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,1)

    
    def test_quality_of_brie_not_bigger_than_max(self):
        items = [
          Item(name="Aged Brie", sell_in=2, quality=50),
        ]
        self.assertEqual(items[0].quality,50)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,50)

    def test_quality_of_sulfuras_doesnt_change(self):
        items = [
          Item(name="Sulfuras, Hand of Ragnaros", sell_in=0, quality=80),
        ]
        self.assertEqual(items[0].quality,80)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,80)

    def test_quality_of_sulfuras_doesnt_change_sell_in_negative(self):
        items = [
          Item(name="Sulfuras, Hand of Ragnaros", sell_in=-1, quality=80),
        ]
        self.assertEqual(items[0].quality,80)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,80)

    def test_quality_of_backstage_increases(self):
        items = [
          Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=15, quality=20),
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,21)

    def test_quality_of_backstage_increases_by_2_when_10_days_sell_in(self):
        items = [
          Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=10, quality=20),
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,22)

    def test_quality_of_backstage_increases_by_3_when_5_days_sell_in(self):
        items = [
          Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=5, quality=20),
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,23)

    def test_quality_of_backstage_goes_to_zero_if_past_sell_in(self):
        items = [
          Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=0, quality=20),
        ]
        self.assertEqual(items[0].quality,20)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,0)

    def test_quality_of_degrades_twice_as_fast(self):
        items = [
          Item(name="Conjured Mana Cake", sell_in=3, quality=6),
        ]
        self.assertEqual(items[0].quality,6)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,4)

    def test_quality_of_degrades_four_times_as_fast_if_sell_in_past(self):
        items = [
          Item(name="Conjured Mana Cake", sell_in=0, quality=6),
        ]
        self.assertEqual(items[0].quality,6)
        GildedRose(items).update_quality()
        self.assertEqual(items[0].quality,2)



if __name__ == '__main__':
    unittest.main()

"""
Item(name="+5 Dexterity Vest", sell_in=10, quality=20),
Item(name="Elixir of the Mongoose", sell_in=5, quality=7),

Item(name="Aged Brie", sell_in=2, quality=0),
Item(name="Sulfuras, Hand of Ragnaros", sell_in=0, quality=80),
Item(name="Sulfuras, Hand of Ragnaros", sell_in=-1, quality=80),
Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=15, quality=20),
Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=10, quality=49),
Item(name="Backstage passes to a TAFKAL80ETC concert", sell_in=5, quality=49),
Item(name="Conjured Mana Cake", sell_in=3, quality=6)
"""