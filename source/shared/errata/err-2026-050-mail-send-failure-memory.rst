:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   .. _err-2026-050-mail-send-failure-memory:

   ERR-2026-050: Failed email transmissions can increase service memory use
   ========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When sending an email notification fails, for example because the mail
   server resets the connection, the prepared message is not released.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Repeated failed transmissions can increase memory use and reduce monitoring
   availability over time.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if Send Email actions are configured and the mail server is
   intermittently unreachable or rejects connections.

   Workarounds
   -----------

   Restore reliable access to the configured mail destination or temporarily
   disable affected email actions where operationally acceptable. Monitor
   memory use and use controlled service restarts if necessary until a
   corrected build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
