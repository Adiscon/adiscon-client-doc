:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   .. _err-2026-035-mail-body-leading-period:

   ERR-2026-035: Certain event text may truncate mail notifications
   ================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   The Send Email action does not apply the SMTP rule for lines that begin with
   a period. Event text that contains such a line can end the message body
   early.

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

   Specially formed event text can truncate or alter notification content and
   disrupt the mail session, affecting reliable alert delivery.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a Send Email action includes event-derived text in the
   message body.

   Workarounds
   -----------

   Until a corrected build is available, avoid including untrusted event text
   in Send Email message bodies and use another configured output to retain
   complete source records.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
