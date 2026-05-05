class TreeStore:
    """
    Дерево с имплементацией методов для поиска элементов.

    :ivar items: исходный список элементов
    :ivar id_items: словарь. Ключ - id элемента, значение - ссылка на сам элемент
    :ivar id_children_items: словарь. Ключ - id элемента, значение - list с дочерними элементами
    """

    def __init__(self, items: list[dict]) -> None:
        """
        Построение индексов по списку элементов для оптимизации поиска.

        :param items: Исходный список элементов вида {'id': 2, 'parent': 1, 'type': 'test'}
        :type items: list[dict]
        """
        self.items = items

        # Оптимизации поисков с помощью хэшмап (т.к. нет требований по памяти).
        self.id_items = dict()
        self.id_children_items = dict()

        # Наполнение индексов.
        for item in self.items:
            self.id_items[item["id"]] = item

            if item["parent"] in self.id_children_items:
                self.id_children_items[item["parent"]].append(item)
            else:
                # Инициализация list, если родитель встречен впервые.
                self.id_children_items[item["parent"]] = [item]

    def getAll(self) -> list[dict]:
        """
        Возврат исходного списка элементов.

        :return: исходный список элементов self.items
        :rtype: list[dict]
        """
        return self.items

    def getItem(self, id: int) -> dict | None:
        """
        Получение объекта элемента по его id.

        :param id: id элемента
        :return: найденный элемент или None
        :rtype: dict or None
        """
        return self.id_items.get(id)

    def getChildren(self, id: int) -> list[dict]:
        """
        Получение списка элементов, являющихся дочерними для того элемента.
        Если нет дочерних элементов, возвращается пустой список.

        :param id: id элемента
        :return: список дочерних элементов
        :rtype: list[dict]
        """
        return self.id_children_items.get(id, [])

    def getAllParents(self, id: int) -> list[dict]:
        """
        Получение списка из цепочки родительских элементов.
        Если цепочка не существует, возвращается пустой список.

        :param id: id элемента
        :return: путь элемента наверх дерева через цепочку родителей к корню дерева
        :rtype: list[dict]
        """
        result = list()
        curr_item = self.getItem(id)

        while curr_item:
            result.append(curr_item)
            curr_item = self.getItem(curr_item["parent"])

        return result


def main():
    items = [
        {"id": 1, "parent": "root"},
        {"id": 2, "parent": 1, "type": "test"},
        {"id": 3, "parent": 1, "type": "test"},
        {"id": 4, "parent": 2, "type": "test"},
        {"id": 5, "parent": 2, "type": "test"},
        {"id": 6, "parent": 2, "type": "test"},
        {"id": 7, "parent": 4, "type": None},
        {"id": 8, "parent": 4, "type": None}
    ]

    ts = TreeStore(items)

    print(ts.getAll())
    print(ts.getItem(7))
    print(ts.getChildren(4))
    print(ts.getChildren(5))
    print(ts.getAllParents(7))


if __name__ == "__main__":
    main()
