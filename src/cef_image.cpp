// Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
// governed by an MIT license that can be found in the LICENSE file.

#include "cef_python.h"

#include "include/cef_image.h"

void
BindCefImage(py::module_& m)
{
    py::class_<CefImage, CefRefPtr<CefImage>>(m, "CefImage")
        .def_static("CreateImage",     &CefImage::CreateImage)
        .def("IsEmpty",                &CefImage::IsEmpty)
        .def("IsSame",                 &CefImage::IsSame)
        .def("AddBitmap",              [](CefImage& self, float scale_factor, int pixel_width, int pixel_height,
                                          cef_color_type_t color_type, cef_alpha_type_t alpha_type, py::buffer pixel_data,
                                          size_t pixel_data_size)
        {
            return self.AddBitmap(scale_factor, pixel_width, pixel_height, color_type, alpha_type,
                                  Buffer(pixel_data, pixel_data_size, false), pixel_data_size);
        })
        .def("AddPNG",                 [](CefImage& self, float scale_factor, py::buffer png_data, size_t png_data_size)
        {
            return self.AddPNG(scale_factor, Buffer(png_data, png_data_size, false), png_data_size);
        })
        .def("AddJPEG",                [](CefImage& self, float scale_factor, py::buffer jpeg_data, size_t jpeg_data_size)
        {
            return self.AddJPEG(scale_factor, Buffer(jpeg_data, jpeg_data_size, false), jpeg_data_size);
        })
        .def("GetWidth",               &CefImage::GetWidth)
        .def("GetHeight",              &CefImage::GetHeight)
        .def("HasRepresentation",      &CefImage::HasRepresentation)
        .def("RemoveRepresentation",   &CefImage::RemoveRepresentation)
        .def("GetRepresentationInfo",  [](CefImage& self, float scale_factor, CType<float> actual_scale_factor,
                                          CType<int> pixel_width, CType<int> pixel_height)
        {
            return self.GetRepresentationInfo(scale_factor, actual_scale_factor, pixel_width, pixel_height);
        })
        .def("GetAsBitmap",            [](CefImage& self, float scale_factor, cef_color_type_t color_type,
                                          cef_alpha_type_t alpha_type, CType<int> pixel_width, CType<int> pixel_height)
        {
            return self.GetAsBitmap(scale_factor, color_type, alpha_type, pixel_width, pixel_height);
        })
        .def("GetAsPNG",               [](CefImage& self, float scale_factor, bool with_transparency,
                                          CType<int> pixel_width, CType<int> pixel_height)
        {
            return self.GetAsPNG(scale_factor, with_transparency, pixel_width, pixel_height);
        })
        .def("GetAsJPEG",              [](CefImage& self, float scale_factor, int quality, CType<int> pixel_width,
                                          CType<int> pixel_height)
        {
            return self.GetAsJPEG(scale_factor, quality, pixel_width, pixel_height);
        });
}
