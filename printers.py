import gdb

class GameEntityPrinter:
    def __init__(self, value):
        self.value = value

    def to_string(self):
        index = int(self.value['index']);
        name = self.value['name'].string()
        return 'GameEntity(%d): "%s"' % (index, name)
    
    def children(self):
        #print('GameEntityPrinter.children')
        for key in ['name', 'index', 'renderParams', 'prev', 'next', 'game']:
            yield key, self.value[key]

class RenderParamsPrinter:
    def __init__(self, value):
        self.value = value
        index = int(self.value['gameIndex'])
        gameLocal = gdb.lookup_global_symbol('game', gdb.SYMBOL_VAR_DOMAIN).value()
        self.pGameEntity = gameLocal['entities'][index]

    def to_string(self):
        text = GameEntityPrinter(self.pGameEntity.dereference()).to_string()
        return text.replace('GameEntity', 'RenderEntity')
    
    def children(self):
        #print('RenderParamsPrinter.children')
        for key in ['color', 'gameIndex']:
            yield key, self.value[key]
        yield ('[game entity]', self.pGameEntity.dereference())

class GameEntityPtrPrinter:
    def __init__(self, value):
        self.ptr = value
        self.value = value.dereference()

    def to_string(self):
        address = '%x ' % int(self.ptr)
        return address + GameEntityPrinter(self.value).to_string()
    
    def children(self):
        return GameEntityPrinter(self.value).children()

class RenderParamsPtrPrinter:
    def __init__(self, value):
        self.ptr = value
        self.value = value.dereference()

    def to_string(self):
        address = '%x ' % int(self.ptr)
        return address + RenderParamsPrinter(self.value).to_string()
    
    def children(self):
        return RenderParamsPrinter(self.value).children()

class MyPrinterCollection(gdb.printing.PrettyPrinter):
    def __init__(self):
        super(MyPrinterCollection, self).__init__('MyPrinterCollection', [])

    def __call__(self, value):
        typename = str(value.type)
        if typename == 'GameEntity':
            return GameEntityPrinter(value)
        if typename == 'GameEntity *':
            return GameEntityPtrPrinter(value)
        if typename == 'RenderParams':
            return RenderParamsPrinter(value)
        if typename == 'RenderParams *':
            return RenderParamsPtrPrinter(value)
        return None

gdb.printing.register_pretty_printer(gdb.current_objfile(), MyPrinterCollection(), replace = True)
