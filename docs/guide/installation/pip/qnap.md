# QNAP (out-of-date)

For Python 2.7 and Pip on QNAP perform the following steps,

1. Install the Python 2.7.12.1 package from the Qnap App Store

2. Log in to your NAS via ssh

3. Enter the command below

   ```console
   $ export PATH=/opt/QPython2/bin:$PATH
   ```

4. Check the correct version of Python is installed and active using

   ```console
   $ python --version
   ```

5. Install Pip using

   ```console
   $ curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
   $ python get-pip.py
   ```

6. Install Flexget using

   ```console
   $ pip install flexget
   ```

7. Create the directory below and add your config.yml

   ```text
   /root/.flexget
   ```

:::{warning}
qnap root is reset after every reboot along with the path changes in step 3. Steps 3 and 7 need to be redone after every reboot. This will be updated with how to enact permanent changes shortly
:::
