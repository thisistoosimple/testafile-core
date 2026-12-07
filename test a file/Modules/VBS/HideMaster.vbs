Function ChangeVisibility(strFile, bHide)
  Set objFSO = CreateObject("Scripting.FileSystemObject")

  If objFSO.FileExists(strFile) Then
    Set objFile = objFSO.GetFile(strFile)
    If bHide Then
      If Not objFile.Attributes And 2 Then
        objFile.Attributes = objFile.Attributes + 2
      End If
    Else
      If objFile.Attributes And 2 Then
        objFile.Attributes = objFile.Attributes - 2
      End If
    End If
  Else
    Set objFolder = objFSO.GetFolder(strFile)
    If bHide Then
      If Not objFolder.Attributes And 2 Then
        objFolder.Attributes = objFolder.Attributes + 2
      End If
    Else
      If objFolder.Attributes And 2 Then
        objFolder.Attributes = objFolder.Attributes - 2
      End If
    End If
  End If
End Function


Function BasculeVisibility(strFile)
  Set objFSO = CreateObject("Scripting.FileSystemObject")

  If objFSO.FileExists(strFile) Then
    Set objFile = objFSO.GetFile(strFile)
    If bHide Then
      If Not objFile.Attributes And 2 Then
        objFile.Attributes = objFile.Attributes + 2
      End If
    Else
      If objFile.Attributes And 2 Then
        objFile.Attributes = objFile.Attributes - 2
      End If
    End If
  Else
    Set objFolder = objFSO.GetFolder(strFile)
    If bHide Then
      If Not objFolder.Attributes And 2 Then
        objFolder.Attributes = objFolder.Attributes + 2
      End If
    Else
      If objFolder.Attributes And 2 Then
        objFolder.Attributes = objFolder.Attributes - 2
      End If
    End If
  End If
End Function





Function CacheTout(strPath, attrib1)
    Dim objFSO, objFolder, objFile
    Set objFSO = CreateObject("Scripting.FileSystemObject")

    If objFSO.FolderExists(strPath) Then
        Set objFolder = objFSO.GetFolder(strPath)
        For Each objFile In objFolder.Files
            ChangeVisibility objFile.Path, attrib1
        Next
        For Each objFolder In objFolder.SubFolders
            CacheTout objFolder.Path, attrib1
            ChangeVisibility objFolder.Path, attrib1
        Next
    ElseIf objFSO.FileExists(strPath) Then
        Set objFile = objFSO.GetFile(strPath)
        ChangeVisibility objFile.Path, attrib1 
    End If
End Function
CacheTout "h", False