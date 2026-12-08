# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias, overload

from .cef_stream import CefStreamReader
from .internal.cef_types import cef_xml_encoding_type_t, cef_xml_node_type_t

class CefXmlReader:
    """
    Class that supports the reading of XML data via the libxml streaming API.
    The methods of this class should only be called on the thread that creates
    the object.
    """

    EncodingType: TypeAlias = cef_xml_encoding_type_t
    NodeType: TypeAlias = cef_xml_node_type_t

    @staticmethod
    def Create(stream: CefStreamReader, encodingType: EncodingType, URI: str, /) -> CefXmlReader | None:
        """
        Create a new CefXmlReader object. The returned object's methods can only
        be called from the thread that created the object.
        """

    def MoveToNextNode(self, /) -> bool:
        """
        Moves the cursor to the next node in the document. This method must be
        called at least once to set the current cursor position. Returns true if
        the cursor position was set successfully.
        """

    def Close(self, /) -> bool:
        """
        Close the document. This should be called directly to ensure that cleanup
        occurs on the correct thread.
        """

    def HasError(self, /) -> bool:
        """
        Returns true if an error has been reported by the XML parser.
        """

    def GetError(self, /) -> str:
        """
        Returns the error string.
        """

    def GetType(self, /) -> NodeType:
        """
        Returns the node type.
        """

    def GetDepth(self, /) -> int:
        """
        Returns the node depth. Depth starts at 0 for the root node.
        """

    def GetLocalName(self, /) -> str:
        """
        Returns the local name. See
        http://www.w3.org/TR/REC-xml-names/#NT-LocalPart for additional details.
        """

    def GetPrefix(self, /) -> str:
        """
        Returns the namespace prefix. See http://www.w3.org/TR/REC-xml-names/ for
        additional details.
        """

    def GetQualifiedName(self, /) -> str:
        """
        Returns the qualified name, equal to (Prefix:)LocalName. See
        http://www.w3.org/TR/REC-xml-names/#ns-qualnames for additional details.
        """

    def GetNamespaceURI(self, /) -> str:
        """
        Returns the URI defining the namespace associated with the node. See
        http://www.w3.org/TR/REC-xml-names/ for additional details.
        """

    def GetBaseURI(self, /) -> str:
        """
        Returns the base URI of the node. See http://www.w3.org/TR/xmlbase/ for
        additional details.
        """

    def GetXmlLang(self, /) -> str:
        """
        Returns the xml:lang scope within which the node resides. See
        http://www.w3.org/TR/REC-xml/#sec-lang-tag for additional details.
        """

    def IsEmptyElement(self, /) -> bool:
        """
        Returns true if the node represents an empty element. "<a/>" is considered
        empty but "<a></a>" is not.
        """

    def HasValue(self, /) -> bool:
        """
        Returns true if the node has a text value.
        """

    def GetValue(self, /) -> str:
        """
        Returns the text value.
        """

    def HasAttributes(self, /) -> bool:
        """
        Returns true if the node has attributes.
        """

    def GetAttributeCount(self, /) -> int:
        """
        Returns the number of attributes.
        """

    @overload
    def GetAttribute(self, index: int, /) -> str:
        """
        Returns the value of the attribute at the specified 0-based index.
        """

    @overload
    def GetAttribute(self, qualifiedName: str, /) -> str:
        """
        Returns the value of the attribute with the specified qualified name.
        """

    @overload
    def GetAttribute(self, localName: str, namespaceURI: str, /) -> str:
        """
        Returns the value of the attribute with the specified local name and
        namespace URI.
        """

    def GetInnerXml(self, /) -> str:
        """
        Returns an XML representation of the current node's children.
        """

    def GetOuterXml(self, /) -> str:
        """
        Returns an XML representation of the current node including its children.
        """

    def GetLineNumber(self, /) -> int:
        """
        Returns the line number for the current node.
        """

    @overload
    def MoveToAttribute(self, index: int, /) -> bool:
        """
        Moves the cursor to the attribute at the specified 0-based index. Returns
        true if the cursor position was set successfully.
        """

    @overload
    def MoveToAttribute(self, qualifiedName: str, /) -> bool:
        """
        Moves the cursor to the attribute with the specified qualified name.
        Returns true if the cursor position was set successfully.
        """

    @overload
    def MoveToAttribute(self, localName: str, namespaceURI: str, /) -> bool:
        """
        Moves the cursor to the attribute with the specified local name and
        namespace URI. Returns true if the cursor position was set successfully.
        """

    def MoveToFirstAttribute(self, /) -> bool:
        """
        Moves the cursor to the first attribute in the current element. Returns
        true if the cursor position was set successfully.
        """

    def MoveToNextAttribute(self, /) -> bool:
        """
        Moves the cursor to the next attribute in the current element. Returns
        true if the cursor position was set successfully.
        """

    def MoveToCarryingElement(self, /) -> bool:
        """
        Moves the cursor back to the carrying element. Returns true if the cursor
        position was set successfully.
        """
