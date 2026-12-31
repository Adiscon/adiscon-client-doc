:orphan:

.. _new-setup-program-update-notes:

What should I know before updating with the new setup program?
==============================================================

Question
--------

A new setup program replaces the previous installer. What is kept during an
update, and what do I need to prepare?

Answer
------

The new setup program keeps the configuration, the license information, the
service account, and the service start type. A few items are not carried
over. Check the points on this page before you update, and always start the
setup program itself instead of an MSI file taken from it.

Keeping the license information does not make an old license valid for a
new major version. See "License for the new major version" below before
you update.

Details
-------

What is kept
~~~~~~~~~~~~

An update with the new setup program keeps:

- the configuration, whether it is stored in the registry or in a
  configuration file
- the license information
- the account and the start type of the service
- the installation folder

License for the new major version
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Versions from 26 on use the new Adiscon license format. License keys in
the old format are not valid for these versions. The update keeps the
stored license information, but the product does not accept an old key.

.. only:: eventreporter

   This affects updates from EventReporter 19.x and earlier.

.. only:: mwagent

   This affects updates from MonitorWare Agent 15.x and earlier.

.. only:: rsyslog

   This affects updates from rsyslog Windows Agent 8.x and earlier.

.. only:: winsyslog or winsyslog_j

   This affects updates from WinSyslog 18.x and earlier.

Before such an update, the setup program shows a warning and asks whether
you want to continue. An unattended update cannot ask. It carries out the
update and repeats the warning in its messages.

Obtain a license in the new format for the product and the new major
version, and enter it in the Configuration Client after the update. Without
a valid license the product runs only for the built-in trial period. After
that period the product is unlicensed.

A license in the new format names the major versions it is valid for. If
you update from version 26 or later to a higher major version, check that
your license covers the new major version. The setup program shows a note
in this case.

.. only:: eventreporter or mwagent or rsyslog

   The service starts after a new installation
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   After a new installation the setup program starts the service. The
   previous installer left the service stopped until you started it or
   restarted Windows. If the service must stay stopped, clear the option to
   start the service in the setup wizard, or pass ``--start-service no``
   when you run the setup program silently. The service remains set to
   start automatically with Windows. An update does not change whether
   the service runs.

.. only:: mwagent or winsyslog or winsyslog_j

   LogAnalyzer is no longer included
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   The new setup program no longer installs Adiscon LogAnalyzer. If the
   previous installer placed LogAnalyzer in the ``loganalyzer`` folder of
   the installation folder, the setup program asks during an update whether
   you want to keep that folder or delete it. Deleting removes all files in
   the folder, including your own. If you keep it, the folder
   stays unchanged. This includes files that you changed or added, such as
   ``config.php``. An unattended update always keeps the folder and names it
   in its messages.

   The setup program no longer updates this copy of LogAnalyzer. To get a
   newer version, download it from the
   `Adiscon LogAnalyzer website <https://loganalyzer.adiscon.com>`_.

   If an update is interrupted, the setup program restores the previous
   installation. Folders below the ``loganalyzer`` folder can then have the
   default access rights. If you assigned your own access rights to
   folders there, check them after an interrupted update.

   When you remove the product, the ``loganalyzer`` folder stays in the
   installation folder. Delete or move it yourself if you no longer need
   it. A new installation into the same folder is only possible after
   that.

.. only:: eventreporter

   LogAnalyzer is no longer included
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   The new setup program no longer installs Adiscon LogAnalyzer. If the
   previous installer placed LogAnalyzer in the ``phplogcon`` folder of
   the installation folder, the setup program asks during an update whether
   you want to keep that folder or delete it. Deleting removes all files in
   the folder, including your own. If you keep it, the folder
   stays unchanged. This includes files that you changed or added, such as
   ``config.php``. An unattended update always keeps the folder and names it
   in its messages.

   The setup program no longer updates this copy of LogAnalyzer. To get a
   newer version, download it from the
   `Adiscon LogAnalyzer website <https://loganalyzer.adiscon.com>`_.

   If an update is interrupted, the setup program restores the previous
   installation. Folders below the ``phplogcon`` folder can then have the
   default access rights. If you assigned your own access rights to
   folders there, check them after an interrupted update.

   When you remove the product, the ``phplogcon`` folder stays in the
   installation folder. Delete or move it yourself if you no longer need
   it. A new installation into the same folder is only possible after
   that.

.. only:: mwagent or rsyslog or winsyslog or winsyslog_j

   Event source "MonitorWare Reporting Subsystem"
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   The previous installer registered the event source
   "MonitorWare Reporting Subsystem" in the Windows Application event log.
   The new setup program no longer registers it, because the service writes
   its events under its own event source.

   When you remove the product with the new setup program, it also removes
   this event source if the entry still points to the removed product. Events
   that were written under this source earlier stay in the event log, but the
   Event Viewer can no longer show their message text. If another, older
   Adiscon product on the same machine registered the event source last, the
   entry stays.

Options of the Configuration Client
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The Configuration Client keeps its own options, such as the window size,
separately for each client version. After an update to a new client
version these options are back at their defaults. The configuration of the
service is not affected.

.. only:: mwagent or rsyslog

   Service that runs under a user account
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   If the service runs under a user account instead of Local System, the
   setup program asks for the password of that account during the update.
   An unattended update is not possible in this case. It ends without
   changing anything and refers you to the setup program's dialog.

.. only:: rsyslog

   Service entry left behind by an earlier removal
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   If an earlier version of rsyslog Windows Agent was removed on a system
   that also has MonitorWare Agent, the previous setup program can leave
   the service entry ``RSyslogWindowsAgent`` behind. The entry is stopped
   and its program file no longer exists.

   The new setup program does not install over such an entry. It names the
   service and its program path and changes nothing. Open a command prompt
   as an administrator, remove the entry, and start the setup program
   again:

   .. code-block:: doscon

      sc delete RSyslogWindowsAgent

   The earlier removal can also leave the default configuration file
   ``C:\ProgramData\Adiscon\RSyslogAgent\rsagent.yaml`` behind. The setup
   program does not install while this file exists. If the file is there,
   move it to another folder before you start the setup program again.
   Otherwise the setup program stops a second time and names the file.

   If the message says that the program file exists, do not delete
   anything. Contact Adiscon support.

.. only:: eventreporter

   Installations for a single user
   ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

   Earlier installers registered the product only for the installing user
   when they were run silently, or when **Only for me** was selected in the
   wizard. The new setup program does not update such an installation and
   ends without changing the system.

   To update in this case:

   1. Export the configuration in the Configuration Client and store the
      file outside the installation folder.
   2. Sign in with the account that installed the product, and remove it in
      the Windows list of installed apps.
   3. Run the new setup program.
   4. Import the configuration.

Installation folder that ordinary users can write to
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The setup program updates an installation only if accounts other than
administrators and SYSTEM cannot change the installation folder. This
typically affects folders directly under a drive, such as
``C:\Adiscon\WinSyslog``, because Windows lets ordinary users write to new
folders there. The previous installer accepted such folders.

In this case the setup program asks whether it should correct the
permissions of the folder. If you agree, administrators and SYSTEM get full
control and Users may read and execute. This applies to the folder and
everything in it. Own permissions on files and folders below it are lost.
If a service or program under a user account writes to this folder, for example
log files, give it another folder or its own permission afterwards. The
corrected permissions stay even if the update stops later.

An unattended update does not correct the permissions by itself. It stops
before it changes anything. The message begins with "The installation
folder" and says that the folder can be changed by accounts other than
administrators. To let the unattended update correct the permissions, add
this option to the call:

.. code-block:: doscon

   --correct-folder-permissions yes

The messages of the update then name the permissions the folder had before.

To correct the permissions yourself instead:

1. Open the properties of the installation folder and select **Security**,
   then **Advanced**.
2. Select **Disable inheritance** and keep the existing entries.
3. Remove the write permissions of all accounts other than administrators
   and SYSTEM. For **Users** and **Authenticated Users** these are usually
   shown as special permissions to create files and folders, or as
   **Modify**. Read permissions can stay.
4. Run the setup program again.

A new installation is only possible into a folder below a protected folder,
such as ``C:\Program Files``. The setup program refuses a folder directly
on a drive and a folder below one that ordinary users can write to.

A configuration file left behind blocks a new installation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

This point concerns a new installation, not an update. If a product
configuration file from an earlier installation still exists in the
product folder under ``C:\ProgramData\Adiscon``, the setup program stops
before it changes anything and names the file. The previous installer
continued in this situation and switched the service to that file without
notice.

The file remains when you uninstall a version installed with the previous
installer. It also remains when you uninstall while the service uses the
registry or another configuration file. Before the new installation, move
the named file to another folder. Take this into account for unattended
installations.

Limits
~~~~~~

- The setup program does not replace an installation of the same or a newer
  version.
- A switch between the international and the Japanese edition of a product
  is not possible in place. Remove the installed edition first.
- If a log file written by the product remains in the installation folder
  after the product was removed, a new installation into the same folder is
  refused. Move the log file away or choose another folder.

Action path
-----------

1. Export the configuration in the Configuration Client as a backup.
2. Check the product-specific points above.
3. Run the setup program with administrative rights.
4. Verify that the service runs and that the configuration is unchanged.

Related information
-------------------

- For rolling out one configuration to several systems, see the FAQ on
  repeatable deployment in this manual.
