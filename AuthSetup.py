import json

import os

Scopes = [

    'https://www.googleapis.com/auth/drive',

    'https://www.googleapis.com/auth/earthengine',

    'https://www.googleapis.com/auth/cloud-platform',

]


def Initialize():

    import ee

    from google.oauth2.credentials import Credentials

    from google.auth.transport.requests import Request

    from google.auth.exceptions import RefreshError

    from googleapiclient.discovery import build

    Secret = os.environ.get('AuthSetup')

    if not Secret:

        from google.colab import userdata

        Secret = userdata.get('AuthSetup')

    Config = json.loads(Secret)

    Credential = Credentials.from_authorized_user_info(Config, Scopes)

    try:

        Credential.refresh(Request())

    except RefreshError:

        raise RuntimeError('OAuth refresh failed. Check or renew AuthSetup in Secrets.') from None

    ee.Initialize(credentials=Credential, project=Config['project_id'])

    Drive = build('drive', 'v3', credentials=Credential, cache_discovery=False)

    return Drive, ee

initialize = Initialize
