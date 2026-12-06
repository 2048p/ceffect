# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

from typing import TypeAlias

from typing_extensions import Buffer

from .internal.cef_types import cef_value_type_t

class CefValue:
    """
    Class that wraps other data value types. Complex types (binary, dictionary
    and list) will be referenced but not owned by this object. Can be used on
    any process and thread.
    """

    @staticmethod
    def Create() -> CefValue | None:
        """
        Creates a new object.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if the underlying data is valid. This will always be true for
        simple types. For complex types (binary, dictionary and list) the
        underlying data may become invalid if owned by another object (e.g. list
        or dictionary) and that other object is then modified or destroyed. This
        value object can be re-used by calling Set*() even if the underlying data
        is invalid.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if the underlying data is owned by another object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the underlying data is read-only. Some APIs may expose
        read-only objects.
        """

    def IsSame(self, that: CefValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data. If true modifications to this object will also affect |that| object
        and vice-versa.
        """

    def IsEqual(self, that: CefValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, /) -> CefValue | None:
        """
        Returns a copy of this object. The underlying data will also be copied.
        """

    def GetType(self, /) -> cef_value_type_t:
        """
        Returns the underlying value type.
        """

    def GetBool(self, /) -> bool:
        """
        Returns the underlying value as type bool.
        """

    def GetInt(self, /) -> int:
        """
        Returns the underlying value as type int.
        """

    def GetDouble(self, /) -> float:
        """
        Returns the underlying value as type double.
        """

    def GetString(self, /) -> str:
        """
        Returns the underlying value as type string.
        """

    def GetBinary(self, /) -> CefBinaryValue | None:
        """
        Returns the underlying value as type binary. The returned reference may
        become invalid if the value is owned by another object or if ownership is
        transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetBinary().
        """

    def GetDictionary(self, /) -> CefDictionaryValue | None:
        """
        Returns the underlying value as type dictionary. The returned reference
        may become invalid if the value is owned by another object or if ownership
        is transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetDictionary().
        """

    def GetList(self, /) -> CefListValue | None:
        """
        Returns the underlying value as type list. The returned reference may
        become invalid if the value is owned by another object or if ownership is
        transferred to another object in the future. To maintain a reference to
        the value after assigning ownership to a dictionary or list pass this
        object to the SetValue() method instead of passing the returned reference
        to SetList().
        """

    def SetNull(self, /) -> bool:
        """
        Sets the underlying value as type null. Returns true if the value was set
        successfully.
        """

    def SetBool(self, value: bool, /) -> bool:
        """
        Sets the underlying value as type bool. Returns true if the value was set
        successfully.
        """

    def SetInt(self, value: int, /) -> bool:
        """
        Sets the underlying value as type int. Returns true if the value was set
        successfully.
        """

    def SetDouble(self, value: float, /) -> bool:
        """
        Sets the underlying value as type double. Returns true if the value was
        set successfully.
        """

    def SetString(self, value: str, /) -> bool:
        """
        Sets the underlying value as type string. Returns true if the value was
        set successfully.
        """

    def SetBinary(self, value: CefBinaryValue | None, /) -> bool:
        """
        Sets the underlying value as type binary. Returns true if the value was
        set successfully. This object keeps a reference to |value| and ownership
        of the underlying data remains unchanged.
        """

    def SetDictionary(self, value: CefDictionaryValue | None, /) -> bool:
        """
        Sets the underlying value as type dict. Returns true if the value was set
        successfully. This object keeps a reference to |value| and ownership of
        the underlying data remains unchanged.
        """

    def SetList(self, value: CefListValue | None, /) -> bool:
        """
        Sets the underlying value as type list. Returns true if the value was set
        successfully. This object keeps a reference to |value| and ownership of
        the underlying data remains unchanged.
        """

class CefBinaryValue:
    """
    Class representing a binary value. Can be used on any process and thread.
    """

    def __buffer__(self, flags: int, /) -> memoryview: ...
    @staticmethod
    def Create(data: Buffer, data_size: int, /) -> CefBinaryValue | None:
        """
        Creates a new object that is not owned by any other object. The specified
        |data| will be copied.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. This object may become invalid if
        the underlying data is owned by another object (e.g. list or dictionary)
        and that other object is then modified or destroyed. Do not call any other
        methods if this method returns false.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if this object is currently owned by another object.
        """

    def IsSame(self, that: CefBinaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data.
        """

    def IsEqual(self, that: CefBinaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, /) -> CefBinaryValue | None:
        """
        Returns a copy of this object. The data in this object will also be
        copied.
        """

    def GetRawData(self, /) -> memoryview:
        """
        Returns a pointer to the beginning of the memory block.
        The returned pointer is valid as long as the CefBinaryValue is alive.
        """

    def GetSize(self, /) -> int:
        """
        Returns the data size.
        """

    def GetData(self, buffer: Buffer, buffer_size: int, data_offset: int, /) -> int:
        """
        Read up to |buffer_size| number of bytes into |buffer|. Reading begins at
        the specified byte |data_offset|. Returns the number of bytes read.
        """

class CefDictionaryValue:
    """
    Class representing a dictionary value. Can be used on any process and
    thread.
    """

    KeyList: TypeAlias = list[str]
    @staticmethod
    def Create() -> CefDictionaryValue | None:
        """
        Creates a new object that is not owned by any other object.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. This object may become invalid if
        the underlying data is owned by another object (e.g. list or dictionary)
        and that other object is then modified or destroyed. Do not call any other
        methods if this method returns false.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if this object is currently owned by another object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the values of this object are read-only. Some APIs may
        expose read-only objects.
        """

    def IsSame(self, that: CefDictionaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data. If true modifications to this object will also affect |that| object
        and vice-versa.
        """

    def IsEqual(self, that: CefDictionaryValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, exclude_empty_children: bool, /) -> CefDictionaryValue | None:
        """
        Returns a writable copy of this object. If |exclude_empty_children| is
        true any empty dictionaries or lists will be excluded from the copy.
        """

    def GetSize(self, /) -> int:
        """
        Returns the number of values.
        """

    def Clear(self, /) -> bool:
        """
        Removes all values. Returns true on success.
        """

    def HasKey(self, key: str, /) -> bool:
        """
        Returns true if the current dictionary has a value for the given key.
        """

    def GetKeys(self, keys: list[str], /) -> bool:
        """
        Reads all keys for this dictionary into the specified vector.
        """

    def Remove(self, key: str, /) -> bool:
        """
        Removes the value at the specified key. Returns true is the value was
        removed successfully.
        """

    def GetType(self, key: str, /) -> cef_value_type_t:
        """
        Returns the value type for the specified key.
        """

    def GetValue(self, key: str, /) -> CefValue | None:
        """
        Returns the value at the specified key. For simple types the returned
        value will copy existing data and modifications to the value will not
        modify this object. For complex types (binary, dictionary and list) the
        returned value will reference existing data and modifications to the value
        will modify this object.
        """

    def GetBool(self, key: str, /) -> bool:
        """
        Returns the value at the specified key as type bool.
        """

    def GetInt(self, key: str, /) -> int:
        """
        Returns the value at the specified key as type int.
        """

    def GetDouble(self, key: str, /) -> float:
        """
        Returns the value at the specified key as type double.
        """

    def GetString(self, key: str, /) -> str:
        """
        Returns the value at the specified key as type string.
        """

    def GetBinary(self, key: str, /) -> CefBinaryValue | None:
        """
        Returns the value at the specified key as type binary. The returned
        value will reference existing data.
        """

    def GetDictionary(self, key: str, /) -> CefDictionaryValue | None:
        """
        Returns the value at the specified key as type dictionary. The returned
        value will reference existing data and modifications to the value will
        modify this object.
        """

    def GetList(self, key: str, /) -> CefListValue | None:
        """
        Returns the value at the specified key as type list. The returned value
        will reference existing data and modifications to the value will modify
        this object.
        """

    def SetValue(self, key: str, value: CefValue | None, /) -> bool:
        """
        Sets the value at the specified key. Returns true if the value was set
        successfully. If |value| represents simple data then the underlying data
        will be copied and modifications to |value| will not modify this object.
        If |value| represents complex data (binary, dictionary or list) then the
        underlying data will be referenced and modifications to |value| will
        modify this object.
        """

    def SetNull(self, key: str, /) -> bool:
        """
        Sets the value at the specified key as type null. Returns true if the
        value was set successfully.
        """

    def SetBool(self, key: str, value: bool, /) -> bool:
        """
        Sets the value at the specified key as type bool. Returns true if the
        value was set successfully.
        """

    def SetInt(self, key: str, value: int, /) -> bool:
        """
        Sets the value at the specified key as type int. Returns true if the
        value was set successfully.
        """

    def SetDouble(self, key: str, value: float, /) -> bool:
        """
        Sets the value at the specified key as type double. Returns true if the
        value was set successfully.
        """

    def SetString(self, key: str, value: str, /) -> bool:
        """
        Sets the value at the specified key as type string. Returns true if the
        value was set successfully.
        """

    def SetBinary(self, key: str, value: CefBinaryValue | None, /) -> bool:
        """
        Sets the value at the specified key as type binary. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

    def SetDictionary(self, key: str, value: CefDictionaryValue | None, /) -> bool:
        """
        Sets the value at the specified key as type dict. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

    def SetList(self, key: str, value: CefListValue | None, /) -> bool:
        """
        Sets the value at the specified key as type list. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

class CefListValue:
    """
    Class representing a list value. Can be used on any process and thread.
    """

    @staticmethod
    def Create() -> CefListValue | None:
        """
        Creates a new object that is not owned by any other object.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. This object may become invalid if
        the underlying data is owned by another object (e.g. list or dictionary)
        and that other object is then modified or destroyed. Do not call any other
        methods if this method returns false.
        """

    def IsOwned(self, /) -> bool:
        """
        Returns true if this object is currently owned by another object.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the values of this object are read-only. Some APIs may
        expose read-only objects.
        """

    def IsSame(self, that: CefListValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have the same underlying
        data. If true modifications to this object will also affect |that| object
        and vice-versa.
        """

    def IsEqual(self, that: CefListValue | None, /) -> bool:
        """
        Returns true if this object and |that| object have an equivalent
        underlying value but are not necessarily the same object.
        """

    def Copy(self, /) -> CefListValue | None:
        """
        Returns a writable copy of this object.
        """

    def SetSize(self, size: int, /) -> bool:
        """
        Sets the number of values. If the number of values is expanded all
        new value slots will default to type null. Returns true on success.
        """

    def GetSize(self, /) -> int:
        """
        Returns the number of values.
        """

    def Clear(self, /) -> bool:
        """
        Removes all values. Returns true on success.
        """

    def Remove(self, index: int, /) -> bool:
        """
        Removes the value at the specified index.
        """

    def GetType(self, index: int, /) -> cef_value_type_t:
        """
        Returns the value type at the specified index.
        """

    def GetValue(self, index: int, /) -> CefValue | None:
        """
        Returns the value at the specified index. For simple types the returned
        value will copy existing data and modifications to the value will not
        modify this object. For complex types (binary, dictionary and list) the
        returned value will reference existing data and modifications to the value
        will modify this object.
        """

    def GetBool(self, index: int, /) -> bool:
        """
        Returns the value at the specified index as type bool.
        """

    def GetInt(self, index: int, /) -> int:
        """
        Returns the value at the specified index as type int.
        """

    def GetDouble(self, index: int, /) -> float:
        """
        Returns the value at the specified index as type double.
        """

    def GetString(self, index: int, /) -> str:
        """
        Returns the value at the specified index as type string.
        """

    def GetBinary(self, index: int, /) -> CefBinaryValue | None:
        """
        Returns the value at the specified index as type binary. The returned
        value will reference existing data.
        """

    def GetDictionary(self, index: int, /) -> CefDictionaryValue | None:
        """
        Returns the value at the specified index as type dictionary. The returned
        value will reference existing data and modifications to the value will
        modify this object.
        """

    def GetList(self, index: int, /) -> CefListValue | None:
        """
        Returns the value at the specified index as type list. The returned
        value will reference existing data and modifications to the value will
        modify this object.
        """

    def SetValue(self, index: int, value: CefValue | None, /) -> bool:
        """
        Sets the value at the specified index. Returns true if the value was set
        successfully. If |value| represents simple data then the underlying data
        will be copied and modifications to |value| will not modify this object.
        If |value| represents complex data (binary, dictionary or list) then the
        underlying data will be referenced and modifications to |value| will
        modify this object.
        """

    def SetNull(self, index: int, /) -> bool:
        """
        Sets the value at the specified index as type null. Returns true if the
        value was set successfully.
        """

    def SetBool(self, index: int, value: bool, /) -> bool:
        """
        Sets the value at the specified index as type bool. Returns true if the
        value was set successfully.
        """

    def SetInt(self, index: int, value: int, /) -> bool:
        """
        Sets the value at the specified index as type int. Returns true if the
        value was set successfully.
        """

    def SetDouble(self, index: int, value: float, /) -> bool:
        """
        Sets the value at the specified index as type double. Returns true if the
        value was set successfully.
        """

    def SetString(self, index: int, value: str, /) -> bool:
        """
        Sets the value at the specified index as type string. Returns true if the
        value was set successfully.
        """

    def SetBinary(self, index: int, value: CefBinaryValue | None, /) -> bool:
        """
        Sets the value at the specified index as type binary. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

    def SetDictionary(self, index: int, value: CefDictionaryValue | None, /) -> bool:
        """
        Sets the value at the specified index as type dict. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

    def SetList(self, index: int, value: CefListValue | None, /) -> bool:
        """
        Sets the value at the specified index as type list. Returns true if the
        value was set successfully. If |value| is currently owned by another
        object then the value will be copied and the |value| reference will not
        change. Otherwise, ownership will be transferred to this object and the
        |value| reference will be invalidated.
        """

CefValueType: TypeAlias = cef_value_type_t
