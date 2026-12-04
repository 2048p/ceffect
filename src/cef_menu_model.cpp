// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_menu_model.h"

void
BindCefMenuModel(py::module_& m)
{
    py::class_<CefMenuModel, CefRefPtr<CefMenuModel>> model(m, "CefMenuModel");

    model
        .def_static("CreateMenuModel", &CefMenuModel::CreateMenuModel)
        .def("IsSubMenu",              &CefMenuModel::IsSubMenu)
        .def("Clear",                  &CefMenuModel::Clear)
        .def("GetCount",               &CefMenuModel::GetCount)
        .def("AddSeparator",           &CefMenuModel::AddSeparator)
        .def("AddItem",                &CefMenuModel::AddItem)
        .def("AddCheckItem",           &CefMenuModel::AddCheckItem)
        .def("AddRadioItem",           &CefMenuModel::AddRadioItem)
        .def("AddSubMenu",             &CefMenuModel::AddSubMenu)
        .def("InsertSeparatorAt",      &CefMenuModel::InsertSeparatorAt)
        .def("InsertItemAt",           &CefMenuModel::InsertItemAt)
        .def("InsertCheckItemAt",      &CefMenuModel::InsertCheckItemAt)
        .def("InsertRadioItemAt",      &CefMenuModel::InsertRadioItemAt)
        .def("InsertSubMenuAt",        &CefMenuModel::InsertSubMenuAt)
        .def("Remove",                 &CefMenuModel::Remove)
        .def("RemoveAt",               &CefMenuModel::RemoveAt)
        .def("GetIndexOf",             &CefMenuModel::GetIndexOf)
        .def("GetCommandIdAt",         &CefMenuModel::GetCommandIdAt)
        .def("SetCommandIdAt",         &CefMenuModel::SetCommandIdAt)
        .def("GetLabel",               &CefMenuModel::GetLabel)
        .def("GetLabelAt",             &CefMenuModel::GetLabelAt)
        .def("SetLabel",               &CefMenuModel::SetLabel)
        .def("SetLabelAt",             &CefMenuModel::SetLabelAt)
        .def("GetType",                &CefMenuModel::GetType)
        .def("GetTypeAt",              &CefMenuModel::GetTypeAt)
        .def("GetGroupId",             &CefMenuModel::GetGroupId)
        .def("GetGroupIdAt",           &CefMenuModel::GetGroupIdAt)
        .def("SetGroupId",             &CefMenuModel::SetGroupId)
        .def("SetGroupIdAt",           &CefMenuModel::SetGroupIdAt)
        .def("GetSubMenu",             &CefMenuModel::GetSubMenu)
        .def("GetSubMenuAt",           &CefMenuModel::GetSubMenuAt)
        .def("IsVisible",              &CefMenuModel::IsVisible)
        .def("IsVisibleAt",            &CefMenuModel::IsVisibleAt)
        .def("SetVisible",             &CefMenuModel::SetVisible)
        .def("SetVisibleAt",           &CefMenuModel::SetVisibleAt)
        .def("IsEnabled",              &CefMenuModel::IsEnabled)
        .def("IsEnabledAt",            &CefMenuModel::IsEnabledAt)
        .def("SetEnabled",             &CefMenuModel::SetEnabled)
        .def("SetEnabledAt",           &CefMenuModel::SetEnabledAt)
        .def("IsChecked",              &CefMenuModel::IsChecked)
        .def("IsCheckedAt",            &CefMenuModel::IsCheckedAt)
        .def("SetChecked",             &CefMenuModel::SetChecked)
        .def("SetCheckedAt",           &CefMenuModel::SetCheckedAt)
        .def("HasAccelerator",         &CefMenuModel::HasAccelerator)
        .def("HasAcceleratorAt",       &CefMenuModel::HasAcceleratorAt)
        .def("SetAccelerator",         &CefMenuModel::SetAccelerator)
        .def("SetAcceleratorAt",       &CefMenuModel::SetAcceleratorAt)
        .def("RemoveAccelerator",      &CefMenuModel::RemoveAccelerator)
        .def("RemoveAcceleratorAt",    &CefMenuModel::RemoveAcceleratorAt)
        .def("GetAccelerator",         [](CefMenuModel& self, int command_id, CType<int> key_code,
                                          CType<bool> shift_pressed, CType<bool> ctrl_pressed, CType<bool> alt_pressed)
        {
            return self.GetAccelerator(command_id, key_code, shift_pressed, ctrl_pressed, alt_pressed);
        })
        .def("GetAcceleratorAt",       [](CefMenuModel& self, size_t index, CType<int> key_code,
                                          CType<bool> shift_pressed, CType<bool> ctrl_pressed, CType<bool> alt_pressed)
        {
            return self.GetAcceleratorAt(index, key_code, shift_pressed, ctrl_pressed, alt_pressed);
        })
        .def("SetColor",               &CefMenuModel::SetColor)
        .def("SetColorAt",             &CefMenuModel::SetColorAt)
        .def("GetColor",               [](CefMenuModel& self, int command_id, cef_menu_color_type_t color_type,
                                          CType<cef_color_t> color)
        {
            return self.GetColor(command_id, color_type, color);
        })
        .def("GetColorAt",             [](CefMenuModel& self, int index, cef_menu_color_type_t color_type,
                                          CType<cef_color_t> color)
        {
            return self.GetColorAt(index, color_type, color);
        })
        .def("SetFontList",            &CefMenuModel::SetFontList)
        .def("SetFontListAt",          &CefMenuModel::SetFontListAt);

    model.attr("MenuItemType") = m.attr("cef_menu_item_type_t");
}
