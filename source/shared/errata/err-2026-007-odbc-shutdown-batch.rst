:orphan:

.. title:: Product errata

.. only:: (mwagent or winsyslog or winsyslog_j or eventreporter) and errata_preview

   .. _err-2026-007-odbc-shutdown-batch:

   ERR-2026-007: ODBC database batches can lose rows during service shutdown
   =========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the Write to Database (ODBC) action groups messages into database
   transactions, a normal service stop can leave the last partial batch
   uncommitted. The database rolls back that transaction when the service
   disconnects.

   Affected products
   -----------------

   The following service builds are affected when the ODBC action has
   **Messages per commit** set above one:

   - **MonitorWare Agent:** ``26.11.0.693`` and ``26.12.0.694``
   - **WinSyslog:** ``26.11.0.778`` and ``26.12.0.779``
   - **EventReporter:** ``26.11.0.613`` and ``26.12.0.614``

   The earliest affected release is still under review.

   Impact
   ------

   The final messages processed by the action before shutdown can be missing
   from the database. A reporting, monitoring, or audit workflow may therefore
   see gaps around service stops or restarts.

   How to determine whether you are affected
   -----------------------------------------

   Check the installed service build and the **Messages per commit** setting
   in each Write to Database (ODBC) action. If you have a separate copy of the
   input, compare its last records before a service stop with the committed
   rows in the destination database.

   Workaround
   ----------

   Pause input where practical. Wait for the database to show that previously
   sent messages have been committed before restarting the service to apply a
   configuration change. Set **Messages per commit** to ``1`` for the
   affected ODBC action. This commits each message separately and may reduce
   database write throughput. Retain the original input where available so
   missing rows can be identified and replayed.

   Resolution status
   -----------------

   A correction is scheduled. Exact service build numbers will be listed
   here after the corrected release is published.

   Revision history
   ----------------

   - **December 4, 2026:** Draft prepared for review.
