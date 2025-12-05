AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]

SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'APP': {
            'client_id': '742675773690-dhqo9kdl58c0tea5jgm5uu7i4sjb2icp.apps.googleusercontent.com',
            'secret': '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',
            'key': ''
        }
    }
}

ACCOUNT_FORMS = {
    'login': 'store.forms.CustomLoginForm',
}

LOGIN_REDIRECT_URL = 'home'
LOGOUT_REDIRECT_URL = 'home'