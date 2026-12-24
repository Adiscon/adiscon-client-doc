:orphan:

.. _shared-service-start-domain-account:

Why Does the Service Not Start After a Reboot When It Uses a Domain Account?
============================================================================

Question
--------

After a Windows reboot, the service is stopped. The Windows System event log
shows this error from the Service Control Manager:

.. code-block:: text

   The account name is invalid or does not exist, or the password is invalid
   for the account name specified.

Starting the service manually later works. What is the reason?

Answer
------

Windows could not sign in with the service account. Windows does this before it
starts the service, so the product was not running yet and could not cause or
handle the error. If the same password works later, a likely reason is that the
domain could not be reached at that moment during startup.

Set the service to **Automatic (Delayed Start)** and enter the account as
``DOMAIN\user``.

Details
-------

* A delayed start gives the network and the domain connection more time to
  become available. It does not guarantee that a domain controller can be
  reached.
* Administrators have reported this error after a reboot with an account entered
  as ``user@domain``, while the same account entered as ``DOMAIN\user`` worked.
  This is practical experience, not documented Windows behavior.
* Do not rely on the **Recovery** tab to solve this problem. Its actions apply
  when a service fails. Here, the sign-in fails before the service process
  starts, so a recovery action may not run.

Action path
-----------

1. Open the Windows Services console and the properties of the service.
2. On the **Log On** tab, check the account. If it is entered as
   ``user@domain``, change it to ``DOMAIN\user`` and enter the password again.
   This applies to normal domain user accounts. Enter a group managed service
   account (gMSA) as ``DOMAIN\name$`` and leave the password fields empty,
   because Windows manages its password.
3. On the **General** tab, set the startup type to
   **Automatic (Delayed Start)**.
4. Plan a reboot and check that the service is running afterwards.

If the service also fails when you start it manually, check in Active Directory
that the account is enabled and not locked, that the password in the service
properties is current, and that the account still has the **Log on as a
service** right.

Important notes
---------------

* With a delayed start, the service begins to receive and process messages
  later after a reboot, typically by a few minutes. Syslog messages that are
  sent over UDP during this time are lost.
* Do not change to the Local System account if the service writes to a network
  share. Local System uses the computer account on the network, and that account
  normally has no permission on the share.
* When the password of a normal domain user account changes, update it in the
  service properties on every server.
* If possible, do not restart the domain controllers at the same time as the
  servers that run the service.
* An upgrade does not prevent this error, because Windows performs the sign-in.

Information for a support call
------------------------------

Export the entries of the Windows System event log from around the reboot.
Event IDs 7000 and 7038 (Service Control Manager) and 5719 (NETLOGON) are
especially useful. Current Windows versions do not always log event 5719, so a
missing entry does not rule out a connection problem.

Related information
-------------------

* `Microsoft: SQL Server services fail to start on a domain member server
  <https://learn.microsoft.com/en-us/troubleshoot/sql/database-engine/startup-shutdown/agent-service-fails-start-stand-alone-server>`__
  (Issue 3 describes a similar situation and also recommends a delayed start)
* `Microsoft: Event 5719 when a domain member starts
  <https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/netlogon-event-id-5719-or-group-policy-event-1129>`__
* `Microsoft Q&A: Services using domain accounts cannot log on after a restart
  <https://learn.microsoft.com/en-us/answers/questions/1291678/windows-services-using-domain-accounts-cannot-logo>`__
  (user reports about the account format)
