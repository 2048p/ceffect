# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from .internal.cef_types import (
    cef_dom_document_type_t,
    cef_dom_form_control_type_t,
    cef_dom_node_type_t,
)
from .internal.cef_types_wrappers import CefRect

class CefDOMVisitor:
    """
    Interface to implement for visiting the DOM. The methods of this class will
    be called on the render process main thread.
    """

    def __init__(self, /) -> None: ...
    def Visit(self, document: CefDOMDocument, /) -> None:
        """
        Method executed for visiting the DOM. The document object passed to this
        method represents a snapshot of the DOM at the time this method is
        executed. DOM objects are only valid for the scope of this method. Do not
        keep references to or attempt to access any DOM objects outside the scope
        of this method.
        """

class CefDOMDocument:
    """
    Class used to represent a DOM document. The methods of this class should
    only be called on the render process main thread thread.
    """

    Type: TypeAlias = cef_dom_document_type_t
    def GetType(self, /) -> cef_dom_document_type_t:
        """
        Returns the document type.
        """

    def GetDocument(self, /) -> CefDOMNode | None:
        """
        Returns the root document node.
        """

    def GetBody(self, /) -> CefDOMNode | None:
        """
        Returns the BODY node of an HTML document.
        """

    def GetHead(self, /) -> CefDOMNode | None:
        """
        Returns the HEAD node of an HTML document.
        """

    def GetTitle(self, /) -> str:
        """
        Returns the title of an HTML document.
        """

    def GetElementById(self, id: str, /) -> CefDOMNode | None:
        """
        Returns the document element with the specified ID value.
        """

    def GetFocusedNode(self, /) -> CefDOMNode | None:
        """
        Returns the node that currently has keyboard focus.
        """

    def HasSelection(self, /) -> bool:
        """
        Returns true if a portion of the document is selected.
        """

    def GetSelectionStartOffset(self, /) -> int:
        """
        Returns the selection offset within the start node.
        """

    def GetSelectionEndOffset(self, /) -> int:
        """
        Returns the selection offset within the end node.
        """

    def GetSelectionAsMarkup(self, /) -> str:
        """
        Returns the contents of this selection as markup.
        """

    def GetSelectionAsText(self, /) -> str:
        """
        Returns the contents of this selection as text.
        """

    def GetBaseURL(self, /) -> str:
        """
        Returns the base URL for the document.
        """

    def GetCompleteURL(self, partialURL: str, /) -> str:
        """
        Returns a complete URL based on the document base URL and the specified
        partial URL.
        """

class CefDOMNode:
    """
    Class used to represent a DOM node. The methods of this class should only be
    called on the render process main thread.
    """

    AttributeMap: TypeAlias = dict[str, str]
    Type: TypeAlias = cef_dom_node_type_t
    FormControlType: TypeAlias = cef_dom_form_control_type_t
    def GetType(self, /) -> cef_dom_node_type_t:
        """
        Returns the type for this node.
        """

    def IsText(self, /) -> bool:
        """
        Returns true if this is a text node.
        """

    def IsElement(self, /) -> bool:
        """
        Returns true if this is an element node.
        """

    def IsEditable(self, /) -> bool:
        """
        Returns true if this is an editable node.
        """

    def IsFormControlElement(self, /) -> bool:
        """
        Returns true if this is a form control element node.
        """

    def GetFormControlElementType(self, /) -> cef_dom_form_control_type_t:
        """
        Returns the type of this form control element node.
        """

    def IsSame(self, that: CefDOMNode | None, /) -> bool:
        """
        Returns true if this object is pointing to the same handle as |that|
        object.
        """

    def GetName(self, /) -> str:
        """
        Returns the name of this node.
        """

    def GetValue(self, /) -> str:
        """
        Returns the value of this node.
        """

    def SetValue(self, value: str, /) -> bool:
        """
        Set the value of this node. Returns true on success.
        """

    def GetAsMarkup(self, /) -> str:
        """
        Returns the contents of this node as markup.
        """

    def GetDocument(self, /) -> CefDOMDocument | None:
        """
        Returns the document associated with this node.
        """

    def GetParent(self, /) -> CefDOMNode | None:
        """
        Returns the parent node.
        """

    def GetPreviousSibling(self, /) -> CefDOMNode | None:
        """
        Returns the previous sibling node.
        """

    def GetNextSibling(self, /) -> CefDOMNode | None:
        """
        Returns the next sibling node.
        """

    def HasChildren(self, /) -> bool:
        """
        Returns true if this node has child nodes.
        """

    def GetFirstChild(self, /) -> CefDOMNode | None:
        """
        Return the first child node.
        """

    def GetLastChild(self, /) -> CefDOMNode | None:
        """
        Returns the last child node.
        """

    def GetElementTagName(self, /) -> str:
        """
        Returns the tag name of this element.
        """

    def HasElementAttributes(self, /) -> bool:
        """
        Returns true if this element has attributes.
        """

    def HasElementAttribute(self, attrName: str, /) -> bool:
        """
        Returns true if this element has an attribute named |attrName|.
        """

    def GetElementAttribute(self, attrName: str, /) -> str:
        """
        Returns the element attribute named |attrName|.
        """

    def GetElementAttributes(self, attrMap: dict[str, str], /) -> None:
        """
        Returns a map of all element attributes.
        """

    def SetElementAttribute(self, attrName: str, value: str, /) -> bool:
        """
        Set the value for the element attribute named |attrName|. Returns true on
        success.
        """

    def GetElementInnerText(self, /) -> str:
        """
        Returns the inner text of the element.
        """

    def GetElementBounds(self, /) -> CefRect:
        """
        Returns the bounds of the element in device pixels. Use
        "window.devicePixelRatio" to convert to/from CSS pixels.
        """
