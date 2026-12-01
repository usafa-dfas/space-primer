Sub ExportPrint
  Dim openOptions(1) As New com.sun.star.beans.PropertyValue
  openOptions(0).Name = "Hidden"
  openOptions(0).Value = True
  openOptions(1).Name = "MacroExecutionMode"
  openOptions(1).Value = 0
  doc = StarDesktop.loadComponentFromURL("@DOCX@", "_blank", 0, openOptions())

  tables = doc.getTextTables()
  For i = 0 To tables.getCount() - 1
    rows = tables.getByIndex(i).getRows()
    For j = 0 To rows.getCount() - 1
      rows.getByIndex(j).IsSplitAllowed = False
    Next j
  Next i

  indexes = doc.getDocumentIndexes()
  For i = 0 To indexes.getCount() - 1
    indexes.getByIndex(i).update()
  Next i

  Dim exportOptions(0) As New com.sun.star.beans.PropertyValue
  exportOptions(0).Name = "FilterName"
  exportOptions(0).Value = "writer_pdf_Export"
  doc.storeToURL("@PDF@", exportOptions())
  doc.close(True)
  StarDesktop.terminate()
End Sub
