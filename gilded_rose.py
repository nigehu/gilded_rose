# -*- coding: utf-8 -*-

class GildedRose(object):

    def __init__(self, items):
        self.items = items

    def update_sulfuras_quality(self, item: Item):
        item.quality = 80

    def update_backstage_pass_quality(self, item: Item):
        if item.sell_in > 10:
            item.quality = item.quality + 1
        elif item.sell_in > 5:
            item.quality = item.quality + 2
        elif item.sell_in > 0:
            item.quality = item.quality + 3
        else:
            item.quality = 0

    def update_aged_brie_quality(self, item: Item):
        if item.sell_in > 0:
            item.quality = item.quality + 1
        else:
            item.quality = item.quality + 2

    def update_mana_cake_quality(self, item: Item):
        if item.sell_in > 0:
            item.quality = item.quality - 2
        else:
            item.quality = item.quality - 4

    def update_default_quality(self, item: Item):
        if item.sell_in > 0:
            item.quality = item.quality - 1
        else:
            item.quality = item.quality - 2

    def update_sell_in(self, item: Item):
        if item.name != "Sulfuras, Hand of Ragnaros":
            item.sell_in = item.sell_in - 1


    def update_quality(self):
        for item in self.items:
            self.update_sell_in(item)

            if item.name == "Aged Brie":
                self.update_aged_brie_quality(item)
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                self.update_backstage_pass_quality(item)
            elif item.name == "Conjured Mana Cake":
                self.update_mana_cake_quality(item)
            else:
                self.update_default_quality(item)

            if item.quality < 0:
                item.quality = 0
            
            if item.quality > 50:
                item.quality = 50

            if item.name == "Sulfuras, Hand of Ragnaros":
                self.update_sulfuras_quality(item)

# DO NOT EDIT
class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)