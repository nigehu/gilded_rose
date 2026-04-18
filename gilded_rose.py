# -*- coding: utf-8 -*-

class GildedRose(object):

    def __init__(self, items):
        self.items = items

    # def get_item_parameters(self, item):
    #     edge_cases = ["Aged Brie", "Backstage passes to a TAFKAL80ETC concert", "Conjured Mana Cake", "Sulfuras, Hand of Ragnaros"]
    #     if item.name not in edge_cases:
    #       return 
    #     if "Aged Brie":
    #         return ('positive', 1)
    #     elif "Backstage passes to a TAFKAL80ETC concert":
    #         if item.sell_in < 11:

    #         if item.sell_in < 6:
    #         return 
    #     elif "Conjured Mana Cake":
    #         return None
    #     elif "Sulfuras, Hand of Ragnaros":
    #         return None


    def update_quality(self):
        for item in self.items:
            if item.name != "Aged Brie" and item.name != "Backstage passes to a TAFKAL80ETC concert":
                if item.quality > 0:
                    if item.name == "Conjured Mana Cake":
                        item.quality = item.quality - 2
                        item.quality = item.quality if item.quality >= 0 else 0
                    elif item.name != "Sulfuras, Hand of Ragnaros":
                        item.quality = item.quality - 1
            elif item.quality < 50:
                item.quality = item.quality + 1
                if item.name == "Backstage passes to a TAFKAL80ETC concert":
                    if item.sell_in < 11:
                        if item.quality < 50:
                            item.quality = item.quality + 1
                    
                    if item.sell_in < 6:
                        if item.quality < 50:
                            item.quality = item.quality + 1
        
            if item.name != "Sulfuras, Hand of Ragnaros":
                item.sell_in = item.sell_in - 1
            
            if item.sell_in < 0:
                if item.name != "Aged Brie":
                    if item.name != "Backstage passes to a TAFKAL80ETC concert":
                        if item.quality > 0:
                            if item.name == "Conjured Mana Cake":
                                item.quality = item.quality - 2
                                item.quality = item.quality if item.quality >= 0 else 0
                            elif item.name != "Sulfuras, Hand of Ragnaros":
                                item.quality = item.quality - 1
                    else:
                        item.quality = item.quality - item.quality
                else:
                    if item.quality < 50:
                        item.quality = item.quality + 1

# DO NOT EDIT
class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)