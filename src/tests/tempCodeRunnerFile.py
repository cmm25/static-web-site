    sentence = node.text
        print(sentence)
        first = sentence.find(delimiter)
        second = sentence.find(delimiter, first+len(delimiter))

        if second == -1:
            raise Exception("Closing delimiter missing")
        result.extend([TextNode(sentence[0:first], TextType.TEXT), TextNode(sentence[first+len(delimiter):second], text_type), TextNode(sentence[second+len(delimiter):], TextType.TEXT)])
        print(result)