## Project Status

2015-11-24

Currently, we are running the tests by hand, but we want to do automated tests in the near future.

Here is the last result of the pyside2 test suite on OS X El Capitan, after issuing the following commands:
```
$ time python3 setup.py build --debug --no-examples --ignore-git --qmake=/usr/local/Cellar/qt5/5.5.1/bin/qmake \
  --build-tests --jobs=9
$ pushd pyside_build/py3.4-qt5.5.1-64bit-debug/pyside2
$ make test
```

```
81% tests passed, 66 tests failed out of 356

Total Test time (real) = 137.67 sec

The following tests FAILED:
	  8 - pysidetest_qvariant_test (Failed)
	 21 - signals_disconnect_test (Failed)
	 27 - signals_multiple_connections_test (Failed)
	 37 - signals_ref06_test (Failed)
	 40 - signals_short_circuit_test (Failed)
	 50 - signals_signal_signature_test (Failed)
	 53 - signals_static_metaobject_test (Failed)
	 66 - QtCore_bug_723 (Failed)
	 67 - QtCore_bug_724 (Failed)
	 84 - QtCore_bug_PYSIDE-164 (Failed)
	 88 - QtCore_deepcopy_test (Failed)
	 99 - QtCore_qabstractfileengine_test (Failed)
	117 - QtCore_qfile_test (Failed)
	119 - QtCore_qinstallmsghandler_test (Failed)
	125 - QtCore_qobject_connect_notify_test (Failed)
	135 - QtCore_qobject_tr_as_instance_test (Failed)
	157 - QtCore_qurl_test (Failed)
	158 - QtCore_repr_test (Failed)
	165 - QtCore_translation_test (Failed)
	177 - QtGui_bug_338 (Failed)
	178 - QtGui_bug_363 (Failed)
	180 - QtGui_bug_389 (Failed)
	185 - QtGui_bug_433 (Failed)
	187 - QtGui_bug_480 (Failed)
	193 - QtGui_bug_547 (Failed)
	197 - QtGui_bug_576 (Failed)
	198 - QtGui_bug_585 (Failed)
	199 - QtGui_bug_589 (Failed)
	208 - QtGui_bug_667 (Failed)
	217 - QtGui_bug_722 (Failed)
	227 - QtGui_bug_834 (Failed)
	232 - QtGui_bug_862 (Failed)
	237 - QtGui_bug_921 (Failed)
	248 - QtGui_bug_1048 (Failed)
	249 - QtGui_bug_1077 (Failed)
	259 - QtGui_missing_symbols_test (Failed)
	263 - QtGui_python_properties_test (Failed)
	275 - QtGui_qfontdialog_test (Failed)
	278 - QtGui_qgraphicsitem_isblocked_test (Failed)
	281 - QtGui_qgraphicsscene_test (Failed)
	284 - QtGui_qinputcontext_test (Failed)
	285 - QtGui_qinputdialog_get_test (Failed)
	290 - QtGui_qlistwidget_test (Failed)
	291 - QtGui_qlistwidgetitem_test (Failed)
	292 - QtGui_qmainwindow_test (Failed)
	293 - QtGui_qmatrix_test (Failed)
	294 - QtGui_qmenuadd_test (Failed)
	308 - QtGui_qshortcut_test (Failed)
	310 - QtGui_qstandarditemmodel_test (Failed)
	317 - QtGui_qtextedit_signal_test (Failed)
	328 - QtGui_returnquadruplesofnumbers_test (Failed)
	333 - QtGui_wrong_return_test (Failed)
	336 - QtNetwork_basic_auth_test (Failed)
	343 - QtUiTools_bug_360 (Failed)
	344 - QtUiTools_bug_376 (Failed)
	345 - QtUiTools_bug_392 (Failed)
	346 - QtUiTools_bug_426 (Failed)
	347 - QtUiTools_bug_552 (Failed)
	348 - QtUiTools_bug_797 (Failed)
	349 - QtUiTools_bug_909 (Failed)
	350 - QtUiTools_bug_913 (Failed)
	351 - QtUiTools_bug_958 (Failed)
	352 - QtUiTools_bug_965 (Failed)
	353 - QtUiTools_bug_1060 (Failed)
	354 - QtUiTools_uiloader_test (Failed)
	355 - QtUiTools_ui_test (Failed)
```