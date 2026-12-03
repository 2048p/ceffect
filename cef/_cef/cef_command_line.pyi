# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

class CefCommandLine:
    """
    Class used to create and/or parse command line arguments. Arguments with
    "--", "-" and, on Windows, "/" prefixes are considered switches. Switches
    will always precede any arguments without switch prefixes. Switches can
    optionally have a value specified using the "=" delimiter (e.g.
    "-switch=value"). An argument of "--" will terminate switch parsing with all
    subsequent tokens, regardless of prefix, being interpreted as non-switch
    arguments. Switch names should be lowercase ASCII and will be converted to
    such if necessary. Switch values will retain the original case and UTF8
    encoding. This class can be used before CefInitialize() is called.
    """

    @staticmethod
    def CreateCommandLine() -> CefCommandLine:
        """
        Create a new CefCommandLine instance.
        """

    @staticmethod
    def GetGlobalCommandLine() -> CefCommandLine:
        """
        Returns the singleton global CefCommandLine object. The returned object
        will be read-only.
        """

    def IsValid(self, /) -> bool:
        """
        Returns true if this object is valid. Do not call any other methods if
        this function returns false.
        """

    def IsReadOnly(self, /) -> bool:
        """
        Returns true if the values of this object are read-only. Some APIs may
        expose read-only objects.
        """

    def Copy(self, /) -> CefCommandLine:
        """
        Returns a writable copy of this object.
        """

    def InitFromArgv(self, argc: int, argv: list[str], /) -> None:
        """
        Initialize the command line with the specified |argc| and |argv| values.
        The first argument must be the name of the program. This method is only
        supported on non-Windows platforms.
        """

    def InitFromString(self, command_line: str, /) -> None:
        """
        Initialize the command line with the string returned by calling
        GetCommandLineW(). This method is only supported on Windows.
        """

    def Reset(self, /) -> None:
        """
        Reset the command-line switches and arguments but leave the program
        component unchanged.
        """

    def GetArgv(self, argv: list[str], /) -> None:
        """
        Retrieve the original command line string as a vector of strings.
        The argv array:
        `{ program, [(--|-|/)switch[=value]]*, [--], [argument]* }`
        """

    def GetCommandLineString(self, /) -> str:
        """
        Constructs and returns the represented command line string. Use this
        method cautiously because quoting behavior is unclear.
        """

    def GetProgram(self, /) -> str:
        """
        Get the program part of the command line string (the first item).
        """

    def SetProgram(self, program: str, /) -> None:
        """
        Set the program part of the command line string (the first item).
        """

    def HasSwitches(self, /) -> bool:
        """
        Returns true if the command line has switches.
        """

    def HasSwitch(self, name: str, /) -> bool:
        """
        Returns true if the command line contains the given switch.
        """

    def GetSwitchValue(self, name: str, /) -> str:
        """
        Returns the value associated with the given switch. If the switch has no
        value or isn't present this method returns the empty string.
        """

    def GetSwitches(self, switches: dict[str, str], /) -> None:
        """
        Returns the map of switch names and values. If a switch has no value an
        empty string is returned.
        """

    def AppendSwitch(self, name: str, /) -> None:
        """
        Add a switch to the end of the command line.
        """

    def AppendSwitchWithValue(self, name: str, value: str, /) -> None:
        """
        Add a switch with the specified value to the end of the command line. If
        the switch has no value pass an empty value string.
        """

    def RemoveSwitch(self, name: str, /) -> None:
        """
        Remove a switch from the command line. If no such switch is present, this
        has no effect.
        """

    def HasArguments(self, /) -> bool:
        """
        True if there are remaining command line arguments.
        """

    def GetArguments(self, arguments: list[str], /) -> None:
        """
        Get the remaining command line arguments.
        """

    def AppendArgument(self, argument: str, /) -> None:
        """
        Add an argument to the end of the command line.
        """

    def PrependWrapper(self, wrapper: str, /) -> None:
        """
        Insert a command before the current command.
        Common for debuggers, like "valgrind" or "gdb --args".
        """
